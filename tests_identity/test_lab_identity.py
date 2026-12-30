"""Local positive/negative tests using only generated keys and fictional claims."""
import secrets
import time
import unittest

import jwt

from platform_lab.lab_identity import AUDIENCE, ISSUER, FixtureIssuer, IdentityVerifier

class IdentityTests(unittest.TestCase):
    def setUp(self):
        self.key = secrets.token_bytes(48)
        self.verifier = IdentityVerifier(self.key)
        self.now = int(time.time())
        self.claims = {"iss": ISSUER, "aud": AUDIENCE, "sub": "alice", "tenant": "blue",
                       "kind": "user", "iat": self.now - 5, "nbf": self.now - 5,
                       "exp": self.now + 120}

    def token(self, **changes):
        return jwt.encode({**self.claims, **changes}, self.key, algorithm="HS256")

    def test_valid_direct_and_delegated_identity(self):
        direct = self.verifier.verify(self.token())
        self.assertEqual((direct.actor, direct.user.subject, direct.workload), ("alice", "alice", None))
        delegated = self.verifier.verify(self.token(sub="blue-reader", kind="workload", delegated_sub="ravi"))
        self.assertEqual((delegated.actor, delegated.user.subject), ("blue-reader", "ravi"))
        self.assertEqual(delegated.workload.visibility, frozenset({"internal"}))

    def test_missing_malformed_and_unbounded_token(self):
        for token in (None, "", b"token", [], "not-a-token", "x" * 4097):
            with self.subTest(token_type=type(token).__name__):
                self.assertIsNone(self.verifier.verify(token))

    def test_wrong_signature_or_algorithm(self):
        other = jwt.encode(self.claims, secrets.token_bytes(48), algorithm="HS256")
        different_alg = jwt.encode(self.claims, self.key, algorithm="HS384")
        self.assertIsNone(self.verifier.verify(other))
        self.assertIsNone(self.verifier.verify(different_alg))

    def test_wrong_issuer_and_audience(self):
        for changes in ({"iss": "urn:fictional:other"}, {"aud": "urn:fictional:other"},
                        {"aud": [AUDIENCE]}):
            with self.subTest(changes=changes):
                self.assertIsNone(self.verifier.verify(self.token(**changes)))

    def test_missing_each_required_claim(self):
        for name in self.claims:
            with self.subTest(claim=name):
                c = {k: v for k, v in self.claims.items() if k != name}
                self.assertIsNone(self.verifier.verify(jwt.encode(c, self.key, algorithm="HS256")))

    def test_invalid_time_and_lifetime(self):
        for changes in ({"exp": self.now - 1}, {"nbf": self.now + 30},
                        {"iat": self.now + 30}, {"exp": self.now + 500},
                        {"iat": True}, {"nbf": str(self.now - 5)},
                        {"exp": float(self.now + 5)}, {"nbf": self.now - 10},
                        {"exp": None}):
            with self.subTest(changes=changes):
                self.assertIsNone(self.verifier.verify(self.token(**changes)))

    def test_unknown_actor_wrong_tenant_or_kind(self):
        for changes in ({"sub": "unknown"}, {"sub": ["alice"]}, {"tenant": "green"},
                        {"tenant": []}, {"kind": "admin"}, {"kind": None}):
            with self.subTest(changes=changes):
                self.assertIsNone(self.verifier.verify(self.token(**changes)))

    def test_no_claimed_roles_scopes_or_unsigned_delegation(self):
        for changes in ({"role": "reviewer"}, {"scopes": ["draft_review"]},
                        {"delegated_sub": "ravi"}, {"kind": "workload", "sub": "blue-reader"},
                        {"kind": "workload", "sub": "blue-reader", "delegated_sub": []}):
            with self.subTest(changes=changes):
                self.assertIsNone(self.verifier.verify(self.token(**changes)))

    def test_delegation_must_be_explicit_and_same_tenant(self):
        for changes in ({"sub": "blue-reader", "delegated_sub": "nora"},
                        {"sub": "blue-reader", "delegated_sub": "mira"},
                        {"sub": "green-reader", "delegated_sub": "bea"},
                        {"sub": "unknown-workload", "delegated_sub": "alice"}):
            with self.subTest(changes=changes):
                self.assertIsNone(self.verifier.verify(self.token(kind="workload", **changes)))

    def test_fixture_keys_are_ephemeral_and_not_interchangeable(self):
        issuer = FixtureIssuer()
        token = issuer.issue("alice", "blue")
        self.assertIsNotNone(issuer.verifier().verify(token))
        self.assertIsNone(FixtureIssuer().verifier().verify(token))
        for key in (b"", "not-bytes", b"short"):
            with self.assertRaises(ValueError):
                IdentityVerifier(key)
