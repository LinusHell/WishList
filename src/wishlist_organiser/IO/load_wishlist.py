import copy
import json
from dataclasses import fields
from datetime import date
from pathlib import Path
from typing import Any

from wishlist_organiser.wishlist.owner import Owner
from wishlist_organiser.wishlist.wish import Priority, Wish
from wishlist_organiser.wishlist.wishlist import WishList


def load_wishlist(fullpath: Path) -> WishList:
    try:
        with open(fullpath, "r", encoding="utf-8") as file:
            wishlist_dict = json.load(file)
    except Exception as e:
        e.add_note("Context: Loading wishlist")
        raise
    if not isinstance(wishlist_dict, dict):
        raise TypeError(
            f"Couldn't load wishlist: json file at {fullpath} must be a mapping."
        )
    return dict_to_wishlist(wishlist_dict)


def dict_to_wishlist(wishlist_dict: dict[str, Any]) -> WishList:
    wd = copy.deepcopy(wishlist_dict)
    valid_keys = [f.name for f in fields(WishList)]
    for key in wd:
        if key not in valid_keys:
            raise TypeError(
                f"Could not convert dictionary to WishList: Invalid key: {key}"
            )
    if "owner_info" not in wd:
        raise KeyError(
            "Could not convert dictionary to WishList: Missing owner_info key"
        )

    wd["owner_info"] = dict_to_owner(wd["owner_info"])
    if "wishes" in wd:
        wish_list = []
        for wish_dict in wd["wishes"]:
            wish_list.append(dict_to_wish(wish_dict))
        wd["wishes"] = wish_list

    temp = None
    if "_last_updated" in wd:
        temp = wd.pop("_last_updated")
    wishlist = WishList(**wd)
    if temp:
        wishlist._last_updated = date.fromisoformat(temp)
    return wishlist


def dict_to_owner(owner_dict: dict[str, Any]) -> Owner:
    od = copy.deepcopy(owner_dict)
    valid_keys = [f.name for f in fields(Owner)]
    for key in od:
        if key not in valid_keys:
            raise TypeError(
                f"Could not convert dictionary to Owner: Invalid key: {key}"
            )
    if "name" not in od:
        raise KeyError("Could not convert dictionary to Owner: Missing name key")
    return Owner(**od)


def dict_to_wish(wish_dict: dict[str, Any]) -> Wish:
    wd = wish_dict.copy()
    valid_keys = [f.name for f in fields(Wish)]
    for key in wd:
        if key not in valid_keys:
            raise TypeError(f"Could not convert dictionary to Wish: Invalid key: {key}")
    if "name" not in wd:
        raise KeyError("Could not convert dictionary to Wish: Missing name key")
    if "priority" in wd:
        wd["priority"] = Priority(wd["priority"])
    return Wish(**wd)
