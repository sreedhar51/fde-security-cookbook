from dataclasses import dataclass
from enum import Enum

class Classification(str, Enum):
    PUBLIC = 'public'
    INTERNAL = 'internal'
    RESTRICTED = 'restricted'

@dataclass(frozen=True)
class Decision:
    allowed: bool
    route: str | None
    reason: str

def decide(role: str, classification: str, destination: str) -> Decision:
    """Pure policy decision; caller must supply trusted metadata, not model output."""
    if role not in {'employee', 'reviewer'}:
        return Decision(False, None, 'unknown_role')
    if classification not in {c.value for c in Classification}:
        return Decision(False, None, 'unknown_classification')
    if destination not in {'local', 'cloud'}:
        return Decision(False, None, 'unknown_destination')
    if classification == 'restricted' and role != 'reviewer':
        return Decision(False, None, 'role_denied')
    if destination == 'cloud' and classification != 'public':
        return Decision(False, None, 'cloud_denied')
    return Decision(True, destination, 'policy_allowed')

def simulate(role: str, classification: str, destination: str) -> dict:
    decision = decide(role, classification, destination)
    # No network, no document contents, no external model, no sensitive logs.
    return {'allowed': decision.allowed, 'route': decision.route,
            'reason': decision.reason,
            'response': 'Synthetic model response' if decision.allowed else None}
