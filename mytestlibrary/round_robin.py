"""
Round-robin elimination (hot potato) helper.
"""
from collections import deque
from typing import Iterable, Any


def round_robin_survivor(players: Iterable[Any], step: int) -> Any:
    """Return the surviving player after repeatedly skipping ``step`` turns.

    Args:
        players: Iterable of participants.
        step: Number of steps to skip before eliminating a participant.

    Raises:
        ValueError: if ``step`` <= 0 or no players are provided.
    """
    if step <= 0:
        raise ValueError("step must be positive")

    queue = deque(players)
    if not queue:
        raise ValueError("players must not be empty")

    skip = (step - 1) % len(queue) if len(queue) else 0
    while len(queue) > 1:
        queue.rotate(-skip)
        queue.popleft()
        # Recalculate skip in case queue length changed relative to step
        skip = (step - 1) % len(queue) if len(queue) else 0

    return queue[0]
