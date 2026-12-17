from dataclasses import dataclass, field
from datetime import date

from .owner import Owner
from .wish import Wish


@dataclass
class WishList:
    owner_info: Owner
    wishes: list[Wish] = field(default_factory=list)
    occasion: str = ""
    show_last_updated: bool = False
    comment: str = ""
    not_wanted: list[str] = field(default_factory=list)
    _last_updated: date = field(init=False, default_factory=date.today)

    @property
    def last_updated(self):
        return self._last_updated
