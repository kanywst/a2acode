"""Turning a session's running cost into the cost of one turn.

Both ACP and the Claude Agent SDK report what a whole session has cost so far,
while a ``Result`` is about one turn.
"""

from __future__ import annotations

# Sessions whose running cost is remembered, so a later turn can be charged only
# for what it added.
_MAX_SESSION_COSTS = 4096


class SessionCosts:
    """The running cost each session last reported.

    Kept per backend rather than per agent process, because a session outlives
    the process: one resumed on a new process carries on from its old total.
    """

    def __init__(self) -> None:
        self._last: dict[str, float] = {}

    def grown(self, session_id: str, amount: float) -> float:
        """Record a new running cost and return what it grew by."""
        if not amount:
            # A crashed run can report zero. Recording it would charge the whole
            # session again to the turn after.
            return 0.0
        # Re-inserted so the bound drops the session quiet the longest.
        last = self._last.pop(session_id, 0.0)
        self._last[session_id] = amount
        if len(self._last) > _MAX_SESSION_COSTS:
            del self._last[next(iter(self._last))]
        # Lower than before means the agent started counting again. Rounded only
        # to drop the noise float subtraction leaves behind.
        return round(amount - last if amount >= last else amount, 10)
