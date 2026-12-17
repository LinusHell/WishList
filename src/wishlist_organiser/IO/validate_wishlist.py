from wishlist_organiser.wishlist.owner import Owner
from wishlist_organiser.wishlist.wish import Wish
from wishlist_organiser.wishlist.wishlist import WishList


def validate_wishlist(wishlist: WishList):
    try:
        validate_owner(wishlist.owner_info)
    except ValueError as e:
        raise ValueError(f"Owner of wishlist {wishlist} is not valid: {e.args[0]}")
    try:
        for wish in wishlist.wishes:
            validate_wish(wish)
    except ValueError as e:
        raise ValueError(f"The wishlist {wishlist} is not valid: {e.args[0]}")


def validate_wish(wish: Wish):
    price_range = wish.appr_price
    if price_range is None:
        return

    match len(price_range):
        case 1:
            price_range_valid = price_range[0] >= 0
        case 2:
            price_range_valid = 0 <= price_range[0] and price_range[0] < price_range[1]
        case _:
            price_range_valid = False
    if not price_range_valid:
        raise ValueError(f"The approximate price of wish {wish} is not a range.")


def validate_owner(owner: Owner):
    if owner.age is None:
        return
    if owner.age <= 0:
        raise ValueError(f"The age of {owner} is not a valid age.")
