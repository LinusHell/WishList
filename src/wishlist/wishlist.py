from dataclasses import dataclass,field
from datetime import date
from .wish import Wish
from .owner import owner

@dataclass
class WishList():
    owner_info: owner
    wishes: list[Wish] = field(default_factory=list)
    occasion: str | None = None
    show_last_updated: bool = False
    comment: str | None = None
    not_wanted: list[str] = field(default_factory=list)
    _last_updated: date = field(init=False, default = date.today())

    @property
    def last_updated(self):
        return self._last_updated
    
    