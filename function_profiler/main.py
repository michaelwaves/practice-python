from dataclasses import dataclass
from typing import List, Literal

@dataclass
class Sample:
    ts: float
    stack: List[str]  # full stack trace at this timestamp (root -> leaf)


@dataclass
class Event:
    ts: float
    kind: Literal["start", "stop"]
    name: str


def convert_to_events(samples: List[Sample]) -> List[Event]:
    """
    Convert a sequence of sampled call stacks into a chronological list of events
    (function starts and stops).
    """
    if not samples:
        return []

    events: List[Event] = []
    prev_stack: List[str] = []

    for sample in samples:
        curr_stack = sample.stack

        # find common prefix length
        i = 0
        while i < len(prev_stack) and i < len(curr_stack) and prev_stack[i] == curr_stack[i]:
            i += 1

        # everything in prev_stack after i has stopped
        for name in reversed(prev_stack[i:]):
            events.append(Event(ts=sample.ts, kind="stop", name=name))

        # everything in curr_stack after i has started
        for name in curr_stack[i:]:
            events.append(Event(ts=sample.ts, kind="start", name=name))

        prev_stack = curr_stack

    return events
