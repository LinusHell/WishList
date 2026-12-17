from dataclasses import dataclass, field
from enum import Enum


class Priority(Enum):
    HIGH = "high"
    NORMAL = "normal"
    LOW = "low"


@dataclass
class Wish:
    name: str
    url: str = ""
    specific: bool = False
    appr_price: list[float] | None = None
    priority: Priority = Priority.LOW
    details: dict[str, str] = field(default_factory=dict)
    note: str = ""
