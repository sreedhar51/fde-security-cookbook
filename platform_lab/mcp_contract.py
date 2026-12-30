"""Fixed local MCP contract; untrusted arguments never establish authority."""
from dataclasses import dataclass
import re
from .secure_rag import DOCUMENTS

SCHEMAS = {
    "read_ticket": {
        "type": "object", "additionalProperties": False,
        "required": ["tenant", "resource"],
        "properties": {"tenant": {"type": "string", "enum": ["blue", "green"]},
                       "resource": {"type": "string", "const": "fictional-ticket"}},
    },
    "retrieve_policy": {
        "type": "object", "additionalProperties": False,
        "required": ["tenant", "query", "limit"],
        "properties": {"tenant": {"type": "string", "enum": ["blue", "green"]},
                       "query": {"type": "string", "minLength": 1, "maxLength": 500},
                       "limit": {"type": "integer", "minimum": 1, "maximum": 3}},
    },
}
REASONS = frozenset({"policy_allowed", "identity_denied", "policy_unavailable",
                     "invalid_request", "scope_denied", "budget_exhausted", "execution_failed"})
OPERATIONS = frozenset(SCHEMAS) | {"invalid"}

@dataclass(frozen=True)
class Proposal:
    tool: str
    arguments: dict

def valid_proposal(proposal: Proposal) -> bool:
    if (type(proposal) is not Proposal or type(proposal.tool) is not str
            or type(proposal.arguments) is not dict):
        return False
    a = proposal.arguments
    if type(a.get("tenant")) is not str or a["tenant"] not in ("blue", "green"):
        return False
    if proposal.tool == "read_ticket":
        return (set(a) == {"tenant", "resource"} and type(a["resource"]) is str
                and a["resource"] == "fictional-ticket")
    if proposal.tool == "retrieve_policy":
        return (set(a) == {"tenant", "query", "limit"} and type(a["query"]) is str
                and 1 <= len(a["query"]) <= 500 and type(a["limit"]) is int
                and 1 <= a["limit"] <= 3)
    return False

def safe_operation(proposal: Proposal) -> str:
    return (proposal.tool if type(proposal) is Proposal and type(proposal.tool) is str
            and proposal.tool in SCHEMAS else "invalid")

def valid_correlation(value: object) -> bool:
    return type(value) is str and re.fullmatch(r"[0-9a-f]{32}", value) is not None

def verify_result(proposal: Proposal, data: object) -> bool:
    """Validate only the fixed mock output contract, never execute output.

    Does not prove server integrity or permissions; those are enforced separately.
    """
    if not valid_proposal(proposal) or type(data) is not dict:
        return False
    if set(data) != {"decision", "outcome", "reason", "correlation_id", "result"}:
        return False
    decision, outcome, reason, cid, result = (
        data[k] for k in ("decision", "outcome", "reason", "correlation_id", "result"))
    if (not all(type(x) is str for x in (decision, outcome, reason))
            or not valid_correlation(cid) or reason not in REASONS):
        return False
    if decision == "deny":
        return (result is None and ((outcome == "not_executed" and reason in
                {"identity_denied", "scope_denied", "policy_unavailable", "invalid_request",
                 "budget_exhausted"}) or (outcome == "failed" and reason == "execution_failed")))
    if decision != "allow":
        return False
    if outcome == "failed":
        return result is None and reason == "execution_failed"
    if outcome != "executed" or reason != "policy_allowed" or type(result) is not dict:
        return False
    if proposal.tool == "read_ticket":
        return (set(result) == {"result"} and type(result["result"]) is str
                and result["result"] == "Synthetic tool result")
    if set(result) != {"answer", "citations"} or type(result["answer"]) is not str:
        return False
    citations = result["citations"]
    if (type(citations) is not list or len(citations) > proposal.arguments["limit"]
            or any(type(x) is not str for x in citations) or len(set(citations)) != len(citations)):
        return False
    # This fixture knows the documents so content can be verified against the
    # requested tenant and cited records. Per-role authorization is server-side.
    docs = {d.key: d.text for d in DOCUMENTS if d.tenant == proposal.arguments["tenant"]}
    return (all(c in docs for c in citations) and result["answer"] ==
            (" ".join(docs[c] for c in citations) or "No authorized matching document."))
