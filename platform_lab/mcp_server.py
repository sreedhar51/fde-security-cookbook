"""Read-only synthetic MCP stdio service. No network listener or arbitrary upstream."""
from dataclasses import asdict
import asyncio
import base64
import os
import uuid

from mcp import types
from mcp.server import Server
from mcp.server.stdio import stdio_server

from .control_plane import ControlPlane, Result
from .lab_identity import IdentityVerifier
from .mcp_contract import Proposal, SCHEMAS, valid_proposal
from .tool_broker import Request

SERVER_MAX_CALLS = 6

def build_server(verifier: IdentityVerifier, token: str, *, policy_enabled: bool = True) -> Server:
    """One process per trusted local launcher identity; no caller-supplied token."""
    plane = ControlPlane(verifier, max_calls=SERVER_MAX_CALLS, policy_enabled=policy_enabled)
    attempts = 0

    async def list_tools(_context, _params):
        return types.ListToolsResult(tools=[
            types.Tool(name=name, description="Read-only fictional fixture.",
                       inputSchema=schema,
                       annotations=types.ToolAnnotations(readOnlyHint=True, destructiveHint=False,
                                                         openWorldHint=False))
            for name, schema in SCHEMAS.items()
        ])

    async def call_tool(_context, params):
        nonlocal attempts
        # Count attempts, including denied known/unknown calls, independently
        # of the client. No await between the budget check and dispatch.
        proposal = Proposal(params.name, params.arguments)
        if attempts >= SERVER_MAX_CALLS:
            result = Result("deny", "not_executed", "budget_exhausted", uuid.uuid4().hex)
        else:
            attempts += 1
            if not valid_proposal(proposal):
                result = Result("deny", "not_executed", "invalid_request", uuid.uuid4().hex)
            elif proposal.tool == "read_ticket":
                a = proposal.arguments
                result = plane.tool(token, Request("read_ticket", a["tenant"], a["resource"]))
            else:
                a = proposal.arguments
                result = plane.retrieve(token, a["tenant"], a["query"], limit=a["limit"])
        # No error text, request body, key or token reflected in output.
        return types.CallToolResult(content=[], structuredContent=asdict(result))

    return Server("fde-readonly-fixture", version="0.3.1",
                  on_list_tools=list_tools, on_call_tool=call_tool)

async def main():
    # Remove fixture secrets from environment after reading; still not a
    # sandbox or secure credential store. Never accept real credentials here.
    try:
        key = base64.b64decode(os.environ.pop("FDE_FIXTURE_KEY", ""), validate=True)
        token = os.environ.pop("FDE_FIXTURE_TOKEN", "")
        if len(key) != 32 or not token:
            raise ValueError
        verifier = IdentityVerifier(key)
    except (ValueError, TypeError):
        raise SystemExit("Local fixture launcher required.") from None
    server = build_server(verifier, token, policy_enabled=os.environ.pop("FDE_FIXTURE_POLICY_ENABLED", "") == "yes")
    async with stdio_server() as (read_stream, write_stream):
        await server.run(read_stream, write_stream, server.create_initialization_options())

if __name__ == "__main__":
    asyncio.run(main())
