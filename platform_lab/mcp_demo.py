"""Real local MCP message exchange with fictional requests, no model/network."""
import asyncio
from dataclasses import asdict
import json

from .audit_chain import verify
from .lab_identity import FixtureIssuer
from .mcp_contract import Proposal
from .mcp_harness import local_session, run

async def demo():
    issuer = FixtureIssuer()
    token = issuer.issue("blue-reader", "blue", delegated_sub="ravi")
    read = Proposal("read_ticket", {"tenant": "blue", "resource": "fictional-ticket"})
    retrieve = Proposal("retrieve_policy", {"tenant": "blue", "query": "office", "limit": 2})
    cross_tenant = Proposal("retrieve_policy", {"tenant": "green", "query": "office", "limit": 2})
    async with local_session(issuer, token) as session:
        reports = {
            "allowed": await run(session, [read, retrieve]),
            "cross_tenant": await run(session, [cross_tenant, read]),
            "unsupported": await run(session, [Proposal("delete_ticket", {})]),
            "repeat": await run(session, [retrieve, retrieve]),
        }
    # Held separately for the verification exercise; not a durable trusted anchor.
    evidence = {}
    for name, report in reports.items():
        checkpoint = report.audit.checkpoint()
        evidence[name] = {"stop": report.stop, "results": report.results,
                          "audit": [asdict(e) for e in report.audit.entries],
                          "checkpoint": asdict(checkpoint),
                          "checkpoint_verified": verify(report.audit.entries, checkpoint)}
    assert reports["allowed"].stop == "completed"
    assert reports["cross_tenant"].stop == "denied"
    assert reports["unsupported"].stop == "invalid_proposal"
    assert reports["repeat"].stop == "repeat"
    print(json.dumps(evidence, indent=2))

if __name__ == "__main__":
    asyncio.run(demo())
