import unittest
from platform_lab.secure_rag import (
    Principal, Document, DOCUMENTS, authenticated_fixture, retrieve, mock_answer
)

class RetrievalTests(unittest.TestCase):
    def test_employee_only_sees_own_internal(self):
        self.assertEqual([d.key for d in retrieve(authenticated_fixture("alice"), "office")], ["blue-office"])

    def test_reviewer_sees_own_internal_and_restricted(self):
        self.assertEqual(set(mock_answer(authenticated_fixture("ravi"), "office")["citations"]),
                         {"blue-office", "blue-review"})

    def test_other_tenant_separated(self):
        self.assertEqual(mock_answer(authenticated_fixture("bea"), "office")["citations"], ["green-office"])

    def test_unknown_and_forged_identity_fail_closed(self):
        for principal in (None, authenticated_fixture("missing"), Principal("alice", "blue", "reviewer"),
                          Principal("alice", "green", "employee"), Principal("unknown", "blue", "employee"), Principal([], "blue", "employee"),
                          authenticated_fixture([])):
            with self.subTest(principal=principal):
                self.assertEqual(retrieve(principal, "office"), ())

    def test_high_scoring_restricted_record_never_enters_context(self):
        docs = DOCUMENTS + (Document("fake", "blue", "restricted", "office policy marker nine"),)
        r = retrieve(authenticated_fixture("alice"), "office policy marker nine", limit=1, documents=docs)
        self.assertEqual([d.key for d in r], ["blue-office"])

    def test_unknown_label_denied(self):
        d = Document("unknown", "blue", "unclassified", "office")
        self.assertEqual(retrieve(authenticated_fixture("ravi"), "office", documents=(d, None, Document("bad", "blue", "internal", None))), ())

    def test_missing_match_and_validation(self):
        self.assertEqual(mock_answer(authenticated_fixture("alice"), "absent")["citations"], [])
        for limit in (0, -1, 11, True, "1"):
            with self.subTest(limit=limit), self.assertRaises(ValueError):
                retrieve(authenticated_fixture("alice"), "office", limit=limit)

    def test_model_context_has_no_foreign_marker_or_citation(self):
        a = mock_answer(authenticated_fixture("alice"), "office marker")
        self.assertNotIn("marker", a["answer"])
        self.assertEqual(a["citations"], ["blue-office"])
