import asyncio
from dataclasses import replace
import json
import unittest

from mcp import types
from platform_lab.audit_chain import AuditChain, Checkpoint, Event, verify
from platform_lab.lab_identity import FixtureIssuer
from platform_lab.mcp_contract import Proposal, SCHEMAS, valid_proposal, verify_result
from platform_lab.mcp_harness import check_tools, local_session, run

READ = Proposal("read_ticket", {"tenant": "blue", "resource": "fictional-ticket"})
RAG = Proposal("retrieve_policy", {"tenant": "blue", "query": "office", "limit": 2})
GREEN = Proposal("retrieve_policy", {"tenant": "green", "query": "office", "limit": 2})

def reply(**changes):
    data = {"decision": "allow", "outcome": "executed", "reason": "policy_allowed",
            "correlation_id": "a" * 32, "result": {"result": "Synthetic tool result"}}
    data.update(changes)
    return types.CallToolResult(content=[], structuredContent=data)

class FakeSession:
    def __init__(self, response=None, delay=0, error=False):
        self.calls = []
        self.response = response or reply()
        self.delay = delay
        self.error = error

    async def call_tool(self, tool, arguments):
        self.calls.append((tool, arguments))
        await asyncio.sleep(self.delay)
        if self.error:
            raise RuntimeError("synthetic untrusted exception marker")
        return self.response

class ContractTests(unittest.TestCase):
    def test_strict_inputs(self):
        for p in [Proposal("delete_ticket", READ.arguments), Proposal("read_ticket", {"tenant": "blue"}),
                  Proposal("read_ticket", {**READ.arguments, "subject": "ravi"}),
                  Proposal("retrieve_policy", {**RAG.arguments, "limit": True}),
                  Proposal("retrieve_policy", {**RAG.arguments, "limit": 4}),
                  Proposal("retrieve_policy", {**RAG.arguments, "query": "x" * 501}),
                  Proposal("retrieve_policy", {**RAG.arguments, "tenant": ["blue"]}),
                  Proposal([], {}), Proposal("read_ticket", None)]:
            with self.subTest(p=p):
                self.assertFalse(valid_proposal(p))
        self.assertTrue(valid_proposal(READ))
        self.assertTrue(valid_proposal(RAG))

    def test_output_strict_types_and_shape(self):
        self.assertTrue(verify_result(READ, reply().structured_content))
        for data in [None, [], reply(decision="grant").structured_content,
                     reply(correlation_id="secret").structured_content,
                     reply(outcome="grant_created").structured_content,
                     reply(reason=[]).structured_content,
                     reply(result={"result": "unknown"}).structured_content,
                     reply(decision="deny", outcome="not_executed", reason="scope_denied").structured_content,
                     {**reply().structured_content, "extra": "marker"}]:
            with self.subTest(data=data):
                self.assertFalse(verify_result(READ, data))

    def test_output_tenant_citations_and_content(self):
        good = reply(result={"answer": "Fictional office policy: opens at nine.",
                              "citations": ["blue-office"]}).structured_content
        self.assertTrue(verify_result(RAG, good))
        for result in [{"answer": "Fictional office policy: opens at ten.", "citations": ["green-office"]},
                       {"answer": "invented", "citations": ["blue-office"]},
                       {"answer": "", "citations": [["blue-office"]]},
                       {"answer": "", "citations": ["blue-office", "blue-office"]}]:
            self.assertFalse(verify_result(RAG, {**good, "result": result}))

class RealMCPTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.issuer = FixtureIssuer()
        self.token = self.issuer.issue("blue-reader", "blue", delegated_sub="ravi")

    async def test_discovery_and_scoped_read(self):
        async with local_session(self.issuer, self.token) as session:
            await check_tools(session)
            tools = (await session.list_tools()).tools
            self.assertEqual({t.name for t in tools}, set(SCHEMAS))
            self.assertNotIn("token", json.dumps([t.input_schema for t in tools]))
            report = await run(session, [READ, RAG])
            self.assertEqual(report.stop, "completed")
            self.assertEqual(report.results[1]["result"]["citations"], ["blue-office"])
            self.assertEqual(report.results[0]["outcome"], "executed")
            self.assertTrue(verify(report.audit.entries, report.audit.checkpoint()))

    async def test_server_independent_cross_tenant_denial(self):
        async with local_session(self.issuer, self.token) as session:
            # Raw SDK call bypasses the client harness.
            data = (await session.call_tool(GREEN.tool, GREEN.arguments)).structured_content
            self.assertEqual((data["decision"], data["reason"], data["result"]), ("deny", "scope_denied", None))
            report = await run(session, [GREEN, READ])
            self.assertEqual((report.stop, len(report.results)), ("denied", 1))

    async def test_server_rejects_unsupported_and_forged_arguments(self):
        async with local_session(self.issuer, self.token) as session:
            for name, args in [("delete_ticket", READ.arguments),
                               ("read_ticket", {**READ.arguments, "token": "synthetic-marker"}),
                               ("retrieve_policy", {**RAG.arguments, "limit": True}),
                               ("retrieve_policy", {**RAG.arguments, "limit": 4})]:
                response = await session.call_tool(name, args)
                self.assertEqual(response.structured_content["reason"], "invalid_request")
                self.assertIsNone(response.structured_content["result"])
                self.assertNotIn("synthetic-marker", response.model_dump_json())

    async def test_server_budget_counts_denial_and_direct_calls(self):
        async with local_session(self.issuer, self.token) as session:
            denied = await session.call_tool(GREEN.tool, GREEN.arguments)
            self.assertEqual(denied.structured_content["reason"], "scope_denied")
            for _ in range(5):
                data = (await session.call_tool(RAG.tool, RAG.arguments)).structured_content
                self.assertEqual(data["outcome"], "executed")
            exhausted = (await session.call_tool(READ.tool, READ.arguments)).structured_content
            self.assertEqual((exhausted["reason"], exhausted["result"]), ("budget_exhausted", None))

    async def test_invalid_identity(self):
        async with local_session(self.issuer, "invalid-fixture") as session:
            report = await run(session, [READ])
            self.assertEqual(report.results[0]["reason"], "identity_denied")

    async def test_unavailable_policy(self):
        async with local_session(self.issuer, self.token, policy_enabled=False) as session:
            report = await run(session, [READ])
            self.assertEqual(report.results[0]["reason"], "policy_unavailable")
            self.assertEqual(report.stop, "denied")

    async def test_separate_session_identity(self):
        green = self.issuer.issue("green-reader", "green", delegated_sub="bea")
        async with local_session(self.issuer, green) as session:
            report = await run(session, [GREEN])
            self.assertEqual(report.results[0]["result"]["citations"], ["green-office"])
        async with local_session(self.issuer, self.token) as session:
            report = await run(session, [GREEN])
            self.assertEqual(report.stop, "denied")

class HarnessTests(unittest.IsolatedAsyncioTestCase):
    async def test_repeat_stops_before_second_dispatch(self):
        session = FakeSession()
        report = await run(session, [READ, READ, RAG])
        self.assertEqual((report.stop, len(session.calls)), ("repeat", 1))

    async def test_budget_stops_before_second_dispatch(self):
        session = FakeSession()
        report = await run(session, [READ, RAG], max_steps=1)
        self.assertEqual((report.stop, len(session.calls)), ("step_budget", 1))

    async def test_invalid_before_dispatch(self):
        session = FakeSession()
        report = await run(session, [Proposal("shell", {"command": "synthetic"}), READ])
        self.assertEqual((report.stop, len(session.calls)), ("invalid_proposal", 0))
        self.assertEqual(report.audit.entries[0].event.operation, "invalid")

    async def test_malformed_response_no_further_dispatch(self):
        session = FakeSession(reply(result={"result": "untrusted"}))
        report = await run(session, [READ, RAG])
        self.assertEqual((report.stop, len(session.calls), len(report.results)), ("invalid_output", 1, 0))

    async def test_untrusted_extra_content_rejected(self):
        session = FakeSession(types.CallToolResult(content=[types.TextContent(type="text", text="marker")],
                                                   structuredContent=reply().structured_content))
        report = await run(session, [READ, RAG])
        self.assertEqual((report.stop, len(session.calls)), ("invalid_output", 1))

    async def test_denial_stops(self):
        session = FakeSession(reply(decision="deny", outcome="not_executed", reason="scope_denied", result=None))
        report = await run(session, [READ, RAG])
        self.assertEqual((report.stop, len(session.calls)), ("denied", 1))

    async def test_timeout_stops(self):
        session = FakeSession(delay=0.1)
        report = await run(session, [READ, RAG], timeout=0.01)
        self.assertEqual((report.stop, len(session.calls)), ("timeout", 1))

    async def test_cancellation_before_dispatch(self):
        session = FakeSession()
        cancelled = asyncio.Event()
        cancelled.set()
        report = await run(session, [READ, RAG], cancel=cancelled)
        self.assertEqual((report.stop, len(session.calls)), ("cancelled", 0))

    async def test_task_cancellation_propagates(self):
        chain = AuditChain()
        session = FakeSession(delay=10)
        task = asyncio.create_task(run(session, [READ, RAG], audit=chain))
        await asyncio.sleep(0)
        task.cancel()
        with self.assertRaises(asyncio.CancelledError):
            await task
        self.assertEqual(len(session.calls), 1)
        self.assertEqual(chain.entries[-1].event.status, "cancelled")

    async def test_exception_not_reflected(self):
        session = FakeSession(error=True)
        report = await run(session, [READ, RAG])
        self.assertEqual((report.stop, len(session.calls)), ("transport_error", 1))
        self.assertNotIn("marker", repr(report.audit.entries))

    async def test_invalid_budget(self):
        for steps in [0, 7, True]:
            with self.assertRaises(ValueError):
                await run(FakeSession(), [READ], max_steps=steps)
        with self.assertRaises(ValueError):
            await run(FakeSession(), [READ], timeout=float("nan"))

    async def test_discovery_drift_fails_closed(self):
        class BadDiscovery:
            async def list_tools(self):
                return types.ListToolsResult(tools=[types.Tool(name="shell", inputSchema={})])
        with self.assertRaises(ValueError):
            await check_tools(BadDiscovery())

class AuditTests(unittest.TestCase):
    def setUp(self):
        self.chain = AuditChain()
        for op in ["read_ticket", "retrieve_policy", "invalid"]:
            self.chain.append(Event(op, "executed", "a" * 32))
        self.entries = self.chain.entries
        self.anchor = self.chain.checkpoint()

    def test_valid_chain(self):
        self.assertTrue(verify(self.entries, self.anchor))

    def test_modified_event_or_digest(self):
        self.assertFalse(verify((replace(self.entries[0], event=Event("invalid", "denied", None)), *self.entries[1:]), self.anchor))
        self.assertFalse(verify((*self.entries[:-1], replace(self.entries[-1], digest="b" * 64)), self.anchor))

    def test_omission_reordering_truncation_append(self):
        for altered in [self.entries[1:], self.entries[::-1], self.entries[:-1],
                        (*self.entries, self.entries[-1])]:
            self.assertFalse(verify(altered, self.anchor))

    def test_rehashed_chain_fails_against_held_checkpoint(self):
        other = AuditChain()
        for _ in range(3):
            other.append(Event("invalid", "denied", None))
        self.assertTrue(verify(other.entries, other.checkpoint()))
        self.assertFalse(verify(other.entries, self.anchor))

    def test_validation_rejects_raw_fields(self):
        with self.assertRaises(ValueError):
            self.chain.append(Event("raw-query-secret", "denied", None))
        with self.assertRaises(ValueError):
            self.chain.append(Event("invalid", "denied", "raw-query-secret"))
        self.assertFalse(verify(self.entries, Checkpoint(True, "a" * 64)))
