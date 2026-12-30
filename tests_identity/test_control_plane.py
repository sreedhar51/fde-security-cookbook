import json
import time
import unittest
from dataclasses import asdict
from unittest.mock import patch

from platform_lab.control_plane import ControlPlane, POLICY_VERSION
from platform_lab.lab_identity import FixtureIssuer
from platform_lab.tool_broker import Request

READ = Request("read_ticket", "blue", "fictional-ticket")
DRAFT = Request("draft_review", "blue", "fictional-ticket")

class ControlPlaneTests(unittest.TestCase):
    def setUp(self):
        self.issuer = FixtureIssuer()
        self.now = int(time.time())
        self.plane = ControlPlane(self.issuer.verifier(), clock=lambda: self.now)
        self.alice = self.issuer.issue("alice", "blue")
        self.ravi = self.issuer.issue("ravi", "blue")
        self.nora = self.issuer.issue("nora", "blue")
        self.mira = self.issuer.issue("mira", "green")
        self.green_reader = self.issuer.issue("green-reader", "green", delegated_sub="mira")
        self.reader = self.issuer.issue("blue-reader", "blue", delegated_sub="ravi")
        self.agent = self.issuer.issue("blue-reviewer", "blue", delegated_sub="ravi")
        self.agent_alice = self.issuer.issue("blue-reviewer", "blue", delegated_sub="alice")
        self.agent_nora = self.issuer.issue("blue-reviewer", "blue", delegated_sub="nora")

    def deny(self, result, reason):
        self.assertEqual((result.decision, result.outcome, result.reason, result.result),
                         ("deny", "not_executed", reason, None))

    def test_direct_retrieval_and_narrower_delegated_visibility(self):
        results = [(self.alice, {"blue-office"}), (self.ravi, {"blue-office", "blue-review"}),
                   (self.reader, {"blue-office"}), (self.agent, {"blue-office", "blue-review"}),
                   (self.agent_alice, {"blue-office"})]
        for token, expected in results:
            with self.subTest(expected=expected):
                r = self.plane.retrieve(token, "blue", "office")
                self.assertEqual((r.decision, r.outcome), ("allow", "executed"))
                self.assertEqual(set(r.result["citations"]), expected)
                self.assertNotIn("green", r.result["answer"])
                if expected == {"blue-office"}:
                    self.assertNotIn("marker", r.result["answer"])
        self.assertEqual(self.plane.retrieve(self.green_reader, "green", "office").result["citations"], ["green-office"])

    def test_invalid_identity_and_cross_tenant_never_retrieve(self):
        with patch("platform_lab.control_plane.retrieve") as downstream:
            self.deny(self.plane.retrieve("unverified", "blue", "office"), "identity_denied")
            self.deny(self.plane.retrieve(self.reader, "green", "office"), "scope_denied")
            downstream.assert_not_called()

    def test_policy_unavailable_never_dispatches(self):
        plane = ControlPlane(self.issuer.verifier(), policy_enabled=False)
        with patch("platform_lab.control_plane.retrieve") as downstream, patch.object(plane, "_broker") as broker:
            self.deny(plane.retrieve(self.ravi, "blue", "office"), "policy_unavailable")
            self.deny(plane.tool(self.ravi, READ), "policy_unavailable")
            self.deny(plane.approve(self.ravi, self.nora, DRAFT), "policy_unavailable")
            downstream.assert_not_called()
            broker.assert_not_called()

    def test_policy_exception_and_ambiguous_verdict_fail_closed(self):
        with patch.object(self.plane, "_permitted", side_effect=RuntimeError("synthetic")):
            self.deny(self.plane.tool(self.ravi, READ), "policy_unavailable")
        with patch.object(self.plane, "_permitted", return_value="unexpected"):
            self.deny(self.plane.tool(self.ravi, READ), "scope_denied")

    def test_verifier_exception_fail_closed(self):
        with patch.object(self.plane._verifier, "verify", side_effect=RuntimeError("secret-marker")), patch.object(self.plane, "_broker") as broker:
            self.deny(self.plane.tool(self.alice, READ), "identity_denied")
            broker.assert_not_called()
        self.assertNotIn("secret-marker", json.dumps([asdict(e) for e in self.plane.audit]))

    def test_malformed_query_limit_tool_and_scope(self):
        with patch("platform_lab.control_plane.retrieve") as downstream, patch.object(self.plane, "_broker") as broker:
            for query, limit in (("", 3), (None, 3), ("x"*501, 3), ("office", True), ("office", 11)):
                self.deny(self.plane.retrieve(self.alice, "blue", query, limit=limit), "invalid_request")
            for req in (None, Request([], "blue", "fictional-ticket"),
                        Request("read_ticket", "blue", "other"), Request("send_email", "blue", "fictional-ticket")):
                self.deny(self.plane.tool(self.alice, req), "invalid_request")
            self.deny(self.plane.tool(self.alice, Request("read_ticket", "green", "fictional-ticket")), "scope_denied")
            downstream.assert_not_called()
            broker.assert_not_called()

    def test_user_and_workload_permissions_intersect(self):
        self.assertEqual(self.plane.tool(self.reader, READ).outcome, "executed")
        with patch.object(self.plane, "_broker") as broker:
            self.deny(self.plane.tool(self.reader, DRAFT), "scope_denied")
            self.deny(self.plane.tool(self.agent_alice, DRAFT), "scope_denied")
            self.deny(self.plane.approve(self.reader, self.nora, DRAFT), "scope_denied")
            broker.assert_not_called()

    def test_grant_independence_and_one_use(self):
        self.deny(self.plane.tool(self.agent, DRAFT), "approval_required")
        for reviewer in (self.ravi, self.alice, self.mira, self.agent_nora):
            self.deny(self.plane.approve(self.agent, reviewer, DRAFT), "approval_denied")
        self.deny(self.plane.approve(self.agent, "invalid", DRAFT), "identity_denied")
        grant = self.plane.approve(self.agent, self.nora, DRAFT)
        self.assertEqual((grant.decision, grant.outcome, grant.result), ("allow", "grant_created", None))
        self.assertEqual(self.plane.audit[-1].reviewer, "nora")
        self.assertEqual(self.plane.tool(self.agent, DRAFT).outcome, "executed")
        self.assertEqual((self.plane.audit[-1].approval_ref, self.plane.audit[-1].reviewer),
                         (grant.correlation_id, "nora"))
        self.deny(self.plane.tool(self.agent, DRAFT), "approval_required")
        self.assertEqual(self.plane.audit[-1].approval_ref, "none")

    def test_grant_separate_direct_user_and_other_delegated_session(self):
        self.assertEqual(self.plane.approve(self.agent, self.nora, DRAFT).outcome, "grant_created")
        self.deny(self.plane.tool(self.ravi, DRAFT), "approval_required")
        self.deny(self.plane.tool(self.agent_nora, DRAFT), "approval_required")
        self.deny(self.plane.tool(self.agent, Request("draft_review", "green", "fictional-ticket")), "scope_denied")
        self.deny(self.plane.tool(self.agent, Request("draft_review", "blue", "other")), "invalid_request")
        self.assertEqual(self.plane.tool(self.agent, DRAFT).outcome, "executed")

    def test_grant_expiry_and_malformed_lifetime(self):
        for lifetime in (0, True, 301):
            self.deny(self.plane.approve(self.agent, self.nora, DRAFT, lifetime=lifetime), "invalid_request")
        self.assertEqual(self.plane.approve(self.agent, self.nora, DRAFT, lifetime=1).outcome, "grant_created")
        self.now += 1
        self.deny(self.plane.tool(self.agent, DRAFT), "approval_required")

    def test_grant_cannot_outlive_requester_or_reviewer_token(self):
        short_reviewer = self.issuer.issue("nora", "blue", lifetime=10)
        self.assertEqual(self.plane.approve(self.agent, short_reviewer, DRAFT, lifetime=300).outcome, "grant_created")
        self.now += 11
        self.deny(self.plane.tool(self.agent, DRAFT), "approval_required")
        self.assertEqual(self.plane.approve(self.agent, self.nora, DRAFT, lifetime=300).outcome, "grant_created")
        self.now += 121
        self.deny(self.plane.tool(self.agent, DRAFT), "identity_denied")

    def test_budget_per_actor_and_user_survives_token_refresh(self):
        plane = ControlPlane(self.issuer.verifier(), max_calls=1)
        self.assertEqual(plane.tool(self.reader, READ).outcome, "executed")
        self.deny(plane.tool(self.issuer.issue("blue-reader", "blue", delegated_sub="ravi"), READ),
                  "budget_exhausted")
        self.assertEqual(plane.tool(self.ravi, READ).outcome, "executed")

    def test_allowed_decision_distinct_from_failed_outcome(self):
        with patch("platform_lab.control_plane.retrieve", side_effect=RuntimeError("untrusted-exception-text")):
            r = self.plane.retrieve(self.ravi, "blue", "office")
        self.assertEqual((r.decision, r.outcome, r.result), ("allow", "failed", None))
        self.assertNotIn("untrusted-exception-text", json.dumps(asdict(self.plane.audit[-1])))

    def test_audit_has_unique_correlation_and_never_raw_input(self):
        marker = "PRIVATE-FICTIONAL-QUERY"
        r1 = self.plane.retrieve(self.agent, "blue", marker)
        r2 = self.plane.tool("untrusted-token-marker", Request("raw-secret-action", "raw-tenant", "raw-resource"))
        r3 = self.plane.approve(self.agent, self.nora, DRAFT)
        events = self.plane.audit
        self.assertEqual([e.correlation_id for e in events], [r1.correlation_id, r2.correlation_id, r3.correlation_id])
        self.assertEqual(len({e.correlation_id for e in events}), 3)
        self.assertEqual((events[0].actor, events[0].delegated_user, events[0].tenant,
                          events[0].policy_version, events[0].resource),
                         ("blue-reviewer", "ravi", "blue", POLICY_VERSION, "document_collection"))
        self.assertEqual(events[1].actor, "unverified")
        serial = json.dumps([asdict(e) for e in events])
        for secret in (self.agent, self.nora, marker, "untrusted-token-marker", "raw-secret-action", "raw-tenant", "raw-resource"):
            self.assertNotIn(secret, serial)
        self.assertIsInstance(events, tuple)
