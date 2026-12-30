"""Offline demo; generated tokens and signing key never printed or persisted."""
import json
from dataclasses import asdict
from .lab_identity import FixtureIssuer
from .control_plane import ControlPlane
from .tool_broker import Request

def main():
    issuer = FixtureIssuer()
    plane = ControlPlane(issuer.verifier())
    employee = issuer.issue("alice", "blue")
    reader = issuer.issue("blue-reader", "blue", delegated_sub="ravi")
    requester = issuer.issue("blue-reviewer", "blue", delegated_sub="ravi")
    reviewer = issuer.issue("nora", "blue")
    draft = Request("draft_review", "blue", "fictional-ticket")
    results = {
        "employee_retrieval": plane.retrieve(employee, "blue", "office"),
        "delegated_reader": plane.retrieve(reader, "blue", "office"),
        "cross_tenant_denied": plane.retrieve(employee, "green", "office"),
        "unverified_denied": plane.tool("invalid-fixture", draft),
        "unapproved_denied": plane.tool(requester, draft),
        "approval": plane.approve(requester, reviewer, draft),
        "approved_draft": plane.tool(requester, draft),
        "replay_denied": plane.tool(requester, draft),
    }
    print(json.dumps({"results": {k: asdict(v) for k, v in results.items()},
                      "audit": [asdict(e) for e in plane.audit]}, indent=2))

if __name__ == "__main__":
    main()
