import unittest
from platform_lab.secure_rag import Principal, authenticated_fixture
from platform_lab.tool_broker import Broker, Request

READ = Request("read_ticket", "blue", "fictional-ticket")
DRAFT = Request("draft_review", "blue", "fictional-ticket")

class BrokerTests(unittest.TestCase):
    def test_read_allowed_and_budget_enforced(self):
        broker = Broker(authenticated_fixture("alice"), 1)
        self.assertTrue(broker.execute(READ, now=0)["allowed"])
        self.assertEqual(broker.execute(READ, now=1)["reason"], "budget_exhausted")

    def test_unknown_tool_tenant_resource_and_identity_denied(self):
        broker = Broker(authenticated_fixture("alice"))
        for request in (Request("unlisted", "blue", "fictional-ticket"),
                        Request("read_ticket", "green", "fictional-ticket"),
                        Request("read_ticket", "blue", "unknown"), Request([], "blue", "fictional-ticket"), DRAFT):
            with self.subTest(request=request):
                self.assertEqual(broker.execute(request, now=0)["reason"], "scope_denied")
        self.assertFalse(Broker(None).execute(READ, now=0)["allowed"])
        self.assertFalse(Broker(Principal([], "blue", "employee")).execute(READ, now=0)["allowed"])
        self.assertFalse(Broker(Principal("alice", "blue", "reviewer")).execute(READ, now=0)["allowed"])

    def test_approval_is_required_and_independent(self):
        broker = Broker(authenticated_fixture("ravi"))
        self.assertEqual(broker.execute(DRAFT, now=1)["reason"], "approval_required")
        for reviewer in ("alice", "ravi", "mira", "unknown"):
            self.assertFalse(broker.approve(authenticated_fixture(reviewer), DRAFT, now=1, expires_at=10))
        self.assertFalse(broker.approve(Principal([], "blue", "reviewer"), DRAFT, now=1, expires_at=10))
        self.assertTrue(broker.approve(authenticated_fixture("nora"), DRAFT, now=1, expires_at=10))
        self.assertTrue(broker.execute(DRAFT, now=2)["allowed"])
        self.assertEqual(broker.execute(DRAFT, now=3)["reason"], "approval_required")

    def test_expired_and_invalid_grants(self):
        broker = Broker(authenticated_fixture("ravi"))
        self.assertFalse(broker.approve(authenticated_fixture("nora"), DRAFT, now=0, expires_at=301))
        self.assertFalse(broker.approve(authenticated_fixture("nora"), READ, now=0, expires_at=2))
        self.assertTrue(broker.approve(authenticated_fixture("nora"), DRAFT, now=0, expires_at=2))
        self.assertEqual(broker.execute(DRAFT, now=2)["reason"], "approval_required")

    def test_invalid_budgets(self):
        for budget in (0, -1, 11, True, "1"):
            with self.subTest(budget=budget), self.assertRaises(ValueError):
                Broker(authenticated_fixture("alice"), budget)

    def test_approval_cannot_authorize_other_resource_or_tenant(self):
        broker = Broker(authenticated_fixture("ravi"))
        self.assertTrue(broker.approve(authenticated_fixture("nora"), DRAFT, now=0, expires_at=10))
        for request in (Request("draft_review", "green", "fictional-ticket"),
                        Request("draft_review", "blue", "other-ticket")):
            self.assertFalse(broker.execute(request, now=1)["allowed"])
        self.assertTrue(broker.execute(DRAFT, now=1)["allowed"])
