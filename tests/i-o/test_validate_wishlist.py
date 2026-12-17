import pytest

from wishlist_organiser.IO.validate_wishlist import (
    validate_owner,
    validate_wish,
)
from wishlist_organiser.wishlist.owner import Owner
from wishlist_organiser.wishlist.wish import Wish


@pytest.mark.parametrize(
    "range",
    [[], [1, 1, 1], [-1], [-1, 5], [5, 1]],
    ids=["empty", "three values", "negative value", "negative range", "second smaller"],
)
def test_wish_price_is_range(range):
    wish = Wish("wish", appr_price=range)
    with pytest.raises(ValueError):
        validate_wish(wish)


@pytest.mark.parametrize("age", [0, -10], ids=["zero", "negative"])
def test_owner_age_positive(age):
    owner = Owner("name", age=age)
    with pytest.raises(ValueError):
        validate_owner(owner)
