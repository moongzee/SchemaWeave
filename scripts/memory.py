from dataclasses import dataclass
from datetime import datetime
from typing import Any, Optional

@dataclass(frozen=True)
class Assertion:
    user: str
    key: str
    value: Any
    scope: str
    observed_at: datetime
    valid_from: datetime
    valid_to: Optional[datetime] = None
    explicit: bool = True
    revoked: bool = False
    source: str = ''

def resolve(assertions, user, key, scope, at):
    candidates = [a for a in assertions if a.user == user and a.key == key
                  and a.scope == scope and a.observed_at <= at
                  and a.valid_from <= at and (a.valid_to is None or at < a.valid_to)]
    if not candidates:
        return ('UNKNOWN', None)
    # Explicit statements outrank inferred ones; ties with conflicting values are unknown.
    best = max((a.explicit, a.observed_at) for a in candidates)
    top = [a for a in candidates if (a.explicit, a.observed_at) == best]
    if any(a.revoked for a in top) or any(a.value != top[0].value for a in top):
        return ('UNKNOWN', None)
    return ('KNOWN', top[0].value)
