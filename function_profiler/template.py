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
    return []

samples = [
Sample(0.5, ['a','b','c','a']),
Sample(1, ['a','a','b','c'])
]

events = [
    Event(0.5,'start','a'),
        Event(0.5,'start','b'),
        Event(0.5,'start','c'),
        Event(0.5,'start','a'),
        Event(1,'stop','a'),
        Event(1,'stop','c'),
        Event(1,'stop','b'),
        Event(1,'start','a'),
        Event(1,'start','b'),
        Event(1,'start','c')
]