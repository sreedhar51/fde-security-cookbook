"""Offline verified-identity policy boundary and sanitized decision evidence.

All tools are mock functions; no network or autonomous execution. The caller
cannot supply a Principal. State is intentionally single-process/in-memory.
"""
from dataclasses import dataclass
from typing import Callable
import time
import uuid

from .lab_identity import Identity, IdentityVerifier
from .secure_rag import DOCUMENTS, authorized, retrieve
from .tool_broker import Broker, Request

POLICY_VERSION = "fixture-v0.3.0"
_ACTIONS = frozenset({"retrieve", "read_ticket", "draft_review", "approve_draft"})
_REASONS = frozenset({"policy_allowed", "identity_denied", "policy_unavailable",
                      "invalid_request", "scope_denied", "approval_required",
                      "approval_denied", "budget_exhausted", "execution_failed"})

@dataclass(frozen=True)
class AuditEvent:
    correlation_id: str
    actor: str
    delegated_user: str
    tenant: str
    operation: str
    resource: str
    reviewer: str
    approval_ref: str
    policy_version: str
    decision: str
    reason: str
    outcome: str

@dataclass(frozen=True)
class Result:
    decision: str
    outcome: str
    reason: str
    correlation_id: str
    result: dict | None = None

class ControlPlane:
    def __init__(self, verifier: IdentityVerifier, *, max_calls: int = 3,
                 policy_enabled: bool = True, clock: Callable[[], int] | None = None):
        if not isinstance(verifier, IdentityVerifier):
            raise ValueError("verified fixture identity adapter required")
        if type(max_calls) is not int or not 1 <= max_calls <= 10:
            raise ValueError("invalid budget")
        if type(policy_enabled) is not bool:
            raise ValueError("invalid policy setting")
        self._verifier = verifier
        self._policy_enabled = policy_enabled
        self._clock = clock or (lambda: int(time.time()))
        self._max_calls = max_calls
        self._brokers: dict[tuple[str, str], Broker] = {}
        self._events: list[AuditEvent] = []
        self._grant_refs: dict[tuple[str, str], tuple[str, str]] = {}

    @property
    def audit(self) -> tuple[AuditEvent, ...]:
        """Snapshot, not a durable/tamper-evident audit store."""
        return tuple(self._events)

    def _record(self, identity: Identity | None, action: str, decision: str,
                reason: str, outcome: str, result: dict | None = None,
                reviewer: str = "none", approval_ref: str = "none") -> Result:
        # Only trusted fixture labels and enumerated values enter the audit.
        cid = uuid.uuid4().hex
        safe_reason = reason if reason in _REASONS else "execution_failed"
        self._events.append(AuditEvent(
            cid, identity.actor if identity else "unverified",
            identity.user.subject if identity and identity.workload else "none",
            identity.user.tenant if identity else "unknown",
            action if action in _ACTIONS else "invalid",
            "document_collection" if action == "retrieve" else (
                "fictional-ticket" if action in _ACTIONS else "unknown"),
            reviewer, approval_ref,
            POLICY_VERSION, decision, safe_reason, outcome,
        ))
        return Result(decision, outcome, safe_reason, cid, result)

    def _denied(self, identity: Identity | None, action: str, reason: str) -> Result:
        return self._record(identity, action, "deny", reason, "not_executed")

    def _identity(self, token: str) -> Identity | None:
        try:
            return self._verifier.verify(token)
        except Exception:
            # A failed verification dependency is not permission. Do not log
            # exception text, which may include an untrusted token.
            return None

    @staticmethod
    def _permitted(identity: Identity, action: str, tenant: str) -> bool:
        if tenant != identity.user.tenant:
            return False
        if identity.workload and action not in identity.workload.actions:
            return False
        return action in ("retrieve", "read_ticket") or (
            action == "draft_review" and identity.user.role == "reviewer"
        )

    def _policy(self, identity: Identity, action: str, tenant: str) -> str | None:
        try:
            if not self._policy_enabled:
                return "policy_unavailable"
            return None if self._permitted(identity, action, tenant) is True else "scope_denied"
        except Exception:
            return "policy_unavailable"

    @staticmethod
    def _session_key(identity: Identity) -> tuple[str, str]:
        return (identity.actor, identity.user.subject)

    def _broker(self, identity: Identity) -> Broker:
        # Direct user and each delegated actor/user session are separate.
        key = self._session_key(identity)
        if key not in self._brokers:
            self._brokers[key] = Broker(identity.user, self._max_calls)
        return self._brokers[key]

    @staticmethod
    def _valid_request(request: Request) -> bool:
        return (type(request) is Request
                and all(type(x) is str for x in (request.tool, request.tenant, request.resource))
                and request.tool in ("read_ticket", "draft_review")
                and request.resource == "fictional-ticket")

    def retrieve(self, token: str, tenant: str, query: str, *, limit: int = 3) -> Result:
        action = "retrieve"
        identity = self._identity(token)
        if identity is None:
            return self._denied(None, action, "identity_denied")
        if (type(tenant) is not str or type(query) is not str or not 1 <= len(query) <= 500
                or type(limit) is not int or not 1 <= limit <= 10):
            return self._denied(identity, action, "invalid_request")
        reason = self._policy(identity, action, tenant)
        if reason:
            return self._denied(identity, action, reason)
        try:
            # Intersect workload visibility with USER entitlement before scoring.
            docs = tuple(d for d in DOCUMENTS if authorized(identity.user, d)
                         and (identity.workload is None or d.visibility in identity.workload.visibility))
            matched = retrieve(identity.user, query, limit=limit, documents=docs)
            result = {"answer": " ".join(d.text for d in matched) or "No authorized matching document.",
                      "citations": [d.key for d in matched]}
            return self._record(identity, action, "allow", "policy_allowed", "executed", result)
        except Exception:
            return self._record(identity, action, "allow", "execution_failed", "failed")

    def tool(self, token: str, request: Request) -> Result:
        action = request.tool if self._valid_request(request) else "invalid"
        identity = self._identity(token)
        if identity is None:
            return self._denied(None, action, "identity_denied")
        if action == "invalid":
            return self._denied(identity, action, "invalid_request")
        reason = self._policy(identity, action, request.tenant)
        if reason:
            return self._denied(identity, action, reason)
        try:
            now = self._clock()
            if type(now) is not int or now >= identity.expires_at:
                return self._denied(identity, action, "identity_denied")
            result = self._broker(identity).execute(request, now=now)
            key = self._session_key(identity)
            if not result["allowed"]:
                if action == "draft_review" and result["reason"] == "approval_required":
                    self._grant_refs.pop(key, None)
                return self._denied(identity, action, result["reason"])
            ref, reviewer = self._grant_refs.pop(key, ("none", "none")) if action == "draft_review" else ("none", "none")
            return self._record(identity, action, "allow", "policy_allowed", "executed",
                                {"result": result["result"]}, reviewer=reviewer, approval_ref=ref)
        except Exception:
            return self._record(identity, action, "deny", "execution_failed", "failed")

    def approve(self, token: str, reviewer_token: str, request: Request,
                *, lifetime: int = 60) -> Result:
        action = "approve_draft"
        identity = self._identity(token)
        reviewer = self._identity(reviewer_token)
        if identity is None or reviewer is None:
            return self._denied(identity, action, "identity_denied")
        if (not self._valid_request(request) or request.tool != "draft_review"
                or type(lifetime) is not int or not 1 <= lifetime <= 300):
            return self._denied(identity, action, "invalid_request")
        reason = self._policy(identity, request.tool, request.tenant)
        if reason:
            return self._denied(identity, action, reason)
        if reviewer.workload is not None:
            return self._denied(identity, action, "approval_denied")
        try:
            now = self._clock()
            if type(now) is not int:
                return self._denied(identity, action, "invalid_request")
            expiry = min(now + lifetime, identity.expires_at, reviewer.expires_at)
            if not self._broker(identity).approve(reviewer.user, request, now=now, expires_at=expiry):
                return self._denied(identity, action, "approval_denied")
            # No tool executed. Grant creation is the audited synthetic outcome.
            grant = self._record(identity, action, "allow", "policy_allowed", "grant_created",
                                 reviewer=reviewer.actor)
            self._grant_refs[self._session_key(identity)] = (grant.correlation_id, reviewer.actor)
            return grant
        except Exception:
            return self._record(identity, action, "deny", "execution_failed", "failed")
