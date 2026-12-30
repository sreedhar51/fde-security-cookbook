"""In-memory hash chain of sanitized harness evidence, not a durable audit store."""
from dataclasses import asdict, dataclass
import hashlib
import json
import re
from .mcp_contract import OPERATIONS, valid_correlation

GENESIS = "0" * 64
STATUSES = frozenset({"executed", "denied", "invalid_proposal", "invalid_output",
                      "transport_error", "timeout", "cancelled", "repeat", "failed",
                      "step_budget", "completed"})
@dataclass(frozen=True)
class Event:
    operation: str
    status: str
    correlation_id: str | None

@dataclass(frozen=True)
class Entry:
    sequence: int
    previous: str
    event: Event
    digest: str

@dataclass(frozen=True)
class Checkpoint:
    count: int
    digest: str

def _valid(event):
    return (type(event) is Event and type(event.operation) is str and event.operation in OPERATIONS
            and type(event.status) is str and event.status in STATUSES
            and (event.correlation_id is None or valid_correlation(event.correlation_id)))

def _digest(sequence, previous, event):
    data = {"sequence": sequence, "previous": previous, "event": asdict(event)}
    return hashlib.sha256(json.dumps(data, sort_keys=True, separators=(",", ":"),
                                     ensure_ascii=True).encode("ascii")).hexdigest()

class AuditChain:
    def __init__(self):
        self._entries: list[Entry] = []

    @property
    def entries(self) -> tuple[Entry, ...]:
        return tuple(self._entries)

    def append(self, event: Event):
        if not _valid(event):
            raise ValueError("invalid sanitized event")
        seq = len(self._entries) + 1
        prev = self.checkpoint().digest
        self._entries.append(Entry(seq, prev, event, _digest(seq, prev, event)))

    def checkpoint(self) -> Checkpoint:
        return Checkpoint(len(self._entries), self._entries[-1].digest if self._entries else GENESIS)

def verify(entries: tuple[Entry, ...], trusted: Checkpoint) -> bool:
    """Compare with an independently retained *trusted* checkpoint."""
    if (type(entries) is not tuple or type(trusted) is not Checkpoint
            or type(trusted.count) is not int or trusted.count != len(entries)
            or type(trusted.digest) is not str or not re.fullmatch(r"[0-9a-f]{64}", trusted.digest)):
        return False
    previous = GENESIS
    for seq, entry in enumerate(entries, 1):
        if (type(entry) is not Entry or type(entry.sequence) is not int or entry.sequence != seq
                or not _valid(entry.event) or entry.previous != previous
                or entry.digest != _digest(seq, previous, entry.event)):
            return False
        previous = entry.digest
    return previous == trusted.digest
