"""Offline retrieval authorization demonstration; NOT a remotely exposed service."""
from dataclasses import dataclass
import re

@dataclass(frozen=True)
class Principal:
    subject: str
    tenant: str
    role: str

@dataclass(frozen=True)
class Document:
    key: str
    tenant: str
    visibility: str
    text: str

# Synthetic entitlement directory. A real adapter must validate identity, issuer,
# audience, tenant membership and freshness before producing trusted context.
DIRECTORY = {
    "alice": Principal("alice", "blue", "employee"),
    "ravi": Principal("ravi", "blue", "reviewer"),
    "nora": Principal("nora", "blue", "reviewer"),
    "bea": Principal("bea", "green", "employee"),
    "mira": Principal("mira", "green", "reviewer"),
}
DOCUMENTS = (
    Document("blue-office", "blue", "internal", "Fictional office policy: opens at nine."),
    Document("blue-review", "blue", "restricted", "Fictional office review: blue marker."),
    Document("green-office", "green", "internal", "Fictional office policy: opens at ten."),
    Document("green-review", "green", "restricted", "Fictional office review: green marker."),
)

def authenticated_fixture(subject: str) -> Principal | None:
    """Select a mock principal. This is NOT identity verification."""
    return DIRECTORY.get(subject) if type(subject) is str else None

def valid_principal(principal: Principal | None) -> bool:
    return (
        type(principal) is Principal
        and type(principal.subject) is str
        and type(principal.tenant) is str
        and type(principal.role) is str
        and DIRECTORY.get(principal.subject) == principal
    )

def authorized(principal: Principal | None, document: Document) -> bool:
    if not valid_principal(principal) or type(document) is not Document:
        return False
    if not all(type(value) is str for value in (document.key, document.tenant, document.visibility, document.text)):
        return False
    if principal.tenant != document.tenant:
        return False
    return document.visibility == "internal" or (
        document.visibility == "restricted" and principal.role == "reviewer"
    )

def retrieve(principal: Principal | None, query: str, *, limit: int = 3,
             documents: tuple[Document, ...] = DOCUMENTS) -> tuple[Document, ...]:
    """Filter before lexical scoring; returned records are the only model context."""
    if type(limit) is not int or not 1 <= limit <= 10 or not isinstance(query, str) or not 1 <= len(query) <= 500:
        raise ValueError("invalid retrieval request")
    terms = set(re.findall(r"[a-z0-9]+", query.lower()))
    # Never score or include unauthorized documents in model context.
    candidates = [doc for doc in documents if authorized(principal, doc)]
    ranked = [
        (len(terms & set(re.findall(r"[a-z0-9]+", doc.text.lower()))), doc)
        for doc in candidates
    ]
    ranked.sort(key=lambda item: (-item[0], item[1].key))
    return tuple(doc for score, doc in ranked if score > 0)[:limit]

def mock_answer(principal: Principal | None, query: str) -> dict:
    docs = retrieve(principal, query)
    return {
        "answer": " ".join(doc.text for doc in docs) if docs else "No authorized matching document.",
        "citations": [doc.key for doc in docs],
    }
