"""Trusted local launcher and finite, deterministic read-only harness."""
import asyncio
from contextlib import asynccontextmanager
from dataclasses import dataclass
import json
import os
from pathlib import Path
import sys
import time

from mcp import ClientSession, types
from mcp.client.stdio import StdioServerParameters, stdio_client

from .audit_chain import AuditChain, Event
from .lab_identity import FixtureIssuer
from .mcp_contract import Proposal, SCHEMAS, safe_operation, valid_proposal, verify_result

@dataclass(frozen=True)
class RunReport:
    stop: str
    results: tuple[dict, ...]
    audit: AuditChain

@asynccontextmanager
async def local_session(issuer: FixtureIssuer, token: str, *, policy_enabled: bool = True):
    """Fixed trusted command; no untrusted server discovery or network access.

    SDK inherits its standard allowlist of environment variables. Test key/token
    travel via launcher environment, not protocol arguments or process argv.
    """
    if type(policy_enabled) is not bool:
        raise ValueError("invalid fixture policy setting")
    env = issuer.stdio_fixture_environment(token)
    env["FDE_FIXTURE_POLICY_ENABLED"] = "yes" if policy_enabled else "no"
    params = StdioServerParameters(
        command=sys.executable, args=["-E", "-s", "-m", "platform_lab.mcp_server"],
        cwd=Path(__file__).resolve().parent.parent,
        env=env,
        encoding_error_handler="strict",
    )
    with open(os.devnull, "w") as safe_stderr:
        async with stdio_client(params, errlog=safe_stderr) as (read, write):
            # The fixed contract below is authoritative; never fetch a
            # server-chosen schema or use its description as instruction.
            async with ClientSession(read, write, read_timeout_seconds=5,
                                     validate_tool_results=False) as session:
                await session.initialize()
                await check_tools(session)
                yield session

async def check_tools(session):
    tools = await session.list_tools()
    if tools.next_cursor is not None or len(tools.tools) != len(SCHEMAS):
        raise ValueError("unexpected discovery")
    found = {t.name: t.input_schema for t in tools.tools}
    if found != SCHEMAS or any(t.output_schema is not None for t in tools.tools):
        raise ValueError("unexpected discovery")

async def run(session, proposals: list[Proposal] | tuple[Proposal, ...], *,
              max_steps: int = 4, timeout: float = 5.0,
              cancel: asyncio.Event | None = None, audit: AuditChain | None = None) -> RunReport:
    """One bounded run; stop on first deny, error, duplicate or cancellation.

    No model, planner, retry, external endpoint or action from tool output.
    Deadline covers dispatch, not process startup/shutdown. Cancellation is
    cooperative between steps; it cannot undo an in-flight read.
    """
    if (type(proposals) not in (list, tuple) or type(max_steps) is not int
            or not 1 <= max_steps <= 6 or type(timeout) not in (int, float)
            or not 0 < timeout <= 30):
        raise ValueError("invalid harness budget")
    chain = audit if audit is not None else AuditChain()
    # Snapshot at most max_steps proposals plus one to detect budget exhaustion.
    work = proposals[:max_steps + 1]
    started = time.monotonic()
    results: list[dict] = []
    seen: set[str] = set()

    def finish(status, operation="invalid", cid=None):
        chain.append(Event(operation, status, cid))
        return RunReport(status, tuple(results), chain)

    for index, proposal in enumerate(work):
        op = safe_operation(proposal)
        if cancel is not None and cancel.is_set():
            return finish("cancelled", op)
        if index >= max_steps:
            return finish("step_budget", op)
        remaining = timeout - (time.monotonic() - started)
        if remaining <= 0:
            return finish("timeout", op)
        if not valid_proposal(proposal):
            return finish("invalid_proposal", op)
        # Capped, validated primitive data only; no logging of request contents.
        proposal = Proposal(proposal.tool, dict(proposal.arguments))
        fingerprint = json.dumps([proposal.tool, proposal.arguments], sort_keys=True, separators=(",", ":"))
        if fingerprint in seen:
            return finish("repeat", op)
        seen.add(fingerprint)
        try:
            async with asyncio.timeout(remaining):
                response = await session.call_tool(proposal.tool, proposal.arguments)
        except TimeoutError:
            return finish("timeout", op)
        except asyncio.CancelledError:
            chain.append(Event(op, "cancelled", None))
            raise
        except Exception:
            return finish("transport_error", op)
        if cancel is not None and cancel.is_set():
            return finish("cancelled", op)
        if time.monotonic() - started >= timeout:
            return finish("timeout", op)
        if (not isinstance(response, types.CallToolResult) or response.is_error
                or response.result_type != "complete" or response.content
                or not verify_result(proposal, response.structured_content)):
            return finish("invalid_output", op)
        data = response.structured_content
        results.append(data)
        cid = data["correlation_id"]
        if data["outcome"] == "failed":
            return finish("failed", op, cid)
        if data["decision"] == "deny":
            return finish("denied", op, cid)
        chain.append(Event(op, "executed", cid))
    return finish("completed")
