from dataclasses import dataclass, field
from enum import Enum

class Priority(Enum):
    HIGH = "high"
    NORMAL = "normal"
    LOW = "low"


@dataclass
class Wish():
    name: str
    url: str
    specific: bool
    appr_price: int
    priority: Priority
    details: dict[str,str]
    note: str
    
    

