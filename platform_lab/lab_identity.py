"""Test-only signed identity adapter. No IdP, token endpoint, or real user data."""
from dataclasses import dataclass
from types import MappingProxyType
import secrets
import time

import jwt

from .secure_rag import Principal, authenticated_fixture

ISSUER = "urn:fde:fictional-test-issuer"
AUDIENCE = "urn:fde:offline-control-plane"
MAX_LIFETIME = 300

@dataclass(frozen=True)
class Workload:
    tenant: str
    delegates: frozenset[str]
    actions: frozenset[str]
    visibility: frozenset[str]

WORKLOADS = MappingProxyType({
    "blue-reader": Workload("blue", frozenset({"alice", "ravi"}),
                            frozenset({"retrieve", "read_ticket"}), frozenset({"internal"})),
    "blue-reviewer": Workload("blue", frozenset({"alice", "ravi", "nora"}),
                              frozenset({"retrieve", "read_ticket", "draft_review"}),
                              frozenset({"internal", "restricted"})),
    "green-reader": Workload("green", frozenset({"bea", "mira"}),
                             frozenset({"retrieve", "read_ticket"}), frozenset({"internal"})),
})
_REQUIRED = frozenset({"iss", "aud", "sub", "iat", "nbf", "exp", "kind", "tenant"})

@dataclass(frozen=True)
class Identity:
    """Internal verified context; never accepted from a request."""
    actor: str
    user: Principal
    workload: Workload | None
    expires_at: int

class IdentityVerifier:
    """Fixed issuer/audience/algorithm and trusted entitlement directory."""
    def __init__(self, key: bytes):
        if type(key) is not bytes or len(key) < 32:
            raise ValueError("test verification key must be at least 32 bytes")
        self._key = key

    def verify(self, token: str) -> Identity | None:
        if type(token) is not str or not 1 <= len(token) <= 4096:
            return None
        try:
            c = jwt.decode(token, self._key, algorithms=["HS256"], issuer=ISSUER,
                           audience=AUDIENCE, options={"require": sorted(_REQUIRED),
                                                      "verify_signature": True,
                                                      "verify_exp": True, "verify_iat": True,
                                                      "verify_nbf": True, "verify_iss": True,
                                                      "verify_aud": True, "strict_aud": True})
        except (jwt.PyJWTError, ValueError, TypeError, OverflowError):
            return None
        # Avoid type confusion and caller-supplied permissions, including signed
        # role/scope claims: entitlements live in the trusted fixture directory.
        if set(c) not in (_REQUIRED, _REQUIRED | {"delegated_sub"}):
            return None
        if any(type(c[k]) is not str for k in ("iss", "aud", "sub", "kind", "tenant")):
            return None
        if any(type(c[k]) is not int for k in ("iat", "nbf", "exp")):
            return None
        if not c["iat"] <= c["nbf"] < c["exp"] <= c["iat"] + MAX_LIFETIME:
            return None
        if c["kind"] == "user" and "delegated_sub" not in c:
            user = authenticated_fixture(c["sub"])
            if user and user.tenant == c["tenant"]:
                return Identity(c["sub"], user, None, c["exp"])
        elif c["kind"] == "workload" and type(c.get("delegated_sub")) is str:
            workload = WORKLOADS.get(c["sub"])
            user = authenticated_fixture(c["delegated_sub"])
            if (workload and user and workload.tenant == user.tenant == c["tenant"]
                    and user.subject in workload.delegates):
                return Identity(c["sub"], user, workload, c["exp"])
        return None

class FixtureIssuer:
    """Local operator/test helper only. Never expose as an issuance endpoint.

    HS256 is intentional for this single-process fixture; verifier and issuer
    possess a shared ephemeral key. This is not a production trust separation.
    """
    def __init__(self):
        self._key = secrets.token_bytes(32)

    def verifier(self) -> IdentityVerifier:
        return IdentityVerifier(self._key)

    def issue(self, subject: str, tenant: str, *, delegated_sub: str | None = None,
              lifetime: int = 120) -> str:
        if type(lifetime) is not int or not 1 <= lifetime <= MAX_LIFETIME:
            raise ValueError("invalid fixture lifetime")
        now = int(time.time())
        claims = {"iss": ISSUER, "aud": AUDIENCE, "sub": subject, "tenant": tenant,
                  "kind": "workload" if delegated_sub is not None else "user",
                  "iat": now, "nbf": now, "exp": now + lifetime}
        if delegated_sub is not None:
            claims["delegated_sub"] = delegated_sub
        return jwt.encode(claims, self._key, algorithm="HS256")

    def stdio_fixture_environment(self, token: str) -> dict[str, str]:
        """Trusted launcher only: pass test key and token to its own child.

        Never use for real credentials or expose to a model/tool argument.
        """
        import base64
        return {"FDE_FIXTURE_KEY": base64.b64encode(self._key).decode("ascii"),
                "FDE_FIXTURE_TOKEN": token}
