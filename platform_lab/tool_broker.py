"""Deterministic, in-memory mock tool authorization and bounded execution."""
from dataclasses import dataclass
from .secure_rag import Principal, valid_principal

@dataclass(frozen=True)
class Request:
    tool: str
    tenant: str
    resource: str

@dataclass(frozen=True)
class Approval:
    owner: str
    request: Request
    expires_at: int

class Broker:
    """Toy broker for a single session. No network, persistence or real side effects."""
    def __init__(self, principal: Principal | None, max_calls: int = 3):
        if type(max_calls) is not int or not 1 <= max_calls <= 10:
            raise ValueError("invalid budget")
        self.principal = principal
        self.remaining = max_calls
        self._approval: Approval | None = None

    def _identity_ok(self) -> bool:
        p = self.principal
        return valid_principal(p)

    def _scope_ok(self, request: Request) -> bool:
        return (
            self._identity_ok()
            and type(request) is Request
            and all(type(value) is str for value in (request.tool, request.tenant, request.resource))
            and request.tenant == self.principal.tenant
            and request.resource == "fictional-ticket"
            and request.tool in {"read_ticket", "draft_review"}
            and (request.tool != "draft_review" or self.principal.role == "reviewer")
        )

    def approve(self, reviewer: Principal | None, request: Request, *, now: int, expires_at: int) -> bool:
        """Mock approval boundary; reviewer identity and clock are trusted fixture inputs."""
        if not (self._scope_ok(request) and request.tool == "draft_review"
                and valid_principal(reviewer)
                and reviewer.role == "reviewer" and reviewer.tenant == request.tenant
                and reviewer.subject != self.principal.subject
                and type(now) is int and type(expires_at) is int and now < expires_at <= now + 300):
            return False
        self._approval = Approval(self.principal.subject, request, expires_at)
        return True

    def execute(self, request: Request, *, now: int) -> dict:
        if not self._scope_ok(request) or type(now) is not int:
            return {"allowed": False, "reason": "scope_denied"}
        if self.remaining <= 0:
            return {"allowed": False, "reason": "budget_exhausted"}
        # The budget counts scoped attempts, including denied approval attempts.
        self.remaining -= 1
        if request.tool == "draft_review":
            grant = self._approval
            if grant is None or grant.owner != self.principal.subject or grant.request != request or now >= grant.expires_at:
                return {"allowed": False, "reason": "approval_required"}
            self._approval = None  # One use within this in-memory session.
        return {"allowed": True, "reason": "policy_allowed", "result": "Synthetic tool result"}
