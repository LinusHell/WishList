import json
from datetime import date

import pytest

from wishlist_organiser.IO.save_wishlist import (
    save_wishlist,
    wishlist_to_json,
    wishlist_to_json_serialiser,
)
from wishlist_organiser.wishlist.owner import Owner
from wishlist_organiser.wishlist.wish import Priority, Wish
from wishlist_organiser.wishlist.wishlist import WishList


@pytest.fixture
def wishlist():
    w = WishList(
        Owner(
            name="Name",
            age=30,
            sizes={"shoesize": "47.5"},
            signature_colors=["blue", "green"],
            hated_colors=["none"],
        ),
        wishes=[
            Wish(
                name="Google",
                url="https://www.google.com/",
                specific=True,
                appr_price=[3320000000000],
                priority=Priority.LOW,
                details={"languages": "all"},
                note="Use recycled wrapping paper.",
            )
        ],
        occasion="Christmas",
        show_last_updated=True,
        comment="A comment",
        not_wanted=["socks"],
    )
    return w


def test_overwrite_on_new_name(wishlist, tmp_path):
    with pytest.raises(FileNotFoundError, match="File does not exist"):
        save_wishlist("test", tmp_path, wishlist, overwrite=True)


def test_save_on_existing_file(wishlist, tmp_path):
    with pytest.raises(FileExistsError, match="File already exists"):
        save_wishlist("test", tmp_path, wishlist, overwrite=False)
        save_wishlist("test", tmp_path, wishlist, overwrite=False)


def test_serialiser_wish():
    wish = Wish(
        name="Google",
        url="https://www.google.com/",
        specific=True,
        appr_price=[3320000000000],
        priority=Priority.LOW,
        details={"languages": "all"},
        note="Use recycled wrapping paper.",
    )
    wish_as_json = """\
{
    "name": "Google",
    "url": "https://www.google.com/",
    "specific": true,
    "appr_price": [
        3320000000000
    ],
    "priority": "low",
    "details": {
        "languages": "all"
    },
    "note": "Use recycled wrapping paper."
}"""
    assert (
        json.dumps(wish, default=wishlist_to_json_serialiser, indent=4) == wish_as_json
    )


def test_serialiser_minimal_wish():
    wish = Wish(name="Google")
    wish_as_json = """\
{
    "name": "Google",
    "url": "",
    "specific": false,
    "appr_price": null,
    "priority": "low",
    "details": {},
    "note": ""
}"""
    assert (
        json.dumps(wish, default=wishlist_to_json_serialiser, indent=4) == wish_as_json
    )


def test_serialiser_owner():
    owner = Owner(
        name="Name",
        age=30,
        sizes={"shoesize": "47.5"},
        signature_colors=["blue", "green"],
        hated_colors=["none"],
    )
    owner_as_json = """\
{
    "name": "Name",
    "age": 30,
    "sizes": {
        "shoesize": "47.5"
    },
    "signature_colors": [
        "blue",
        "green"
    ],
    "hated_colors": [
        "none"
    ]
}"""
    assert (
        json.dumps(owner, default=wishlist_to_json_serialiser, indent=4)
        == owner_as_json
    )


def test_serialiser_minimal_owner():
    owner = Owner(name="Name")
    owner_as_json = """\
{
    "name": "Name",
    "age": null,
    "sizes": {},
    "signature_colors": [],
    "hated_colors": []
}"""
    assert (
        json.dumps(owner, default=wishlist_to_json_serialiser, indent=4)
        == owner_as_json
    )


def test_minimal_wishlist_to_json():
    minimal = WishList(Owner(name="Max"))
    minimal_as_json = """\
{
    "owner_info": {
        "name": "Max",
        "age": null,
        "sizes": {},
        "signature_colors": [],
        "hated_colors": []
    },
    "wishes": [],
    "occasion": "",
    "show_last_updated": false,
    "comment": "",
    "not_wanted": [],
    "_last_updated": "TODAY"
}""".replace("TODAY", date.today().isoformat())
    assert wishlist_to_json(minimal) == minimal_as_json


def test_wishlist_to_json(wishlist):
    wishlist_as_json = """\
{
    "owner_info": {
        "name": "Name",
        "age": 30,
        "sizes": {
            "shoesize": "47.5"
        },
        "signature_colors": [
            "blue",
            "green"
        ],
        "hated_colors": [
            "none"
        ]
    },
    "wishes": [
        {
            "name": "Google",
            "url": "https://www.google.com/",
            "specific": true,
            "appr_price": [
                3320000000000
            ],
            "priority": "low",
            "details": {
                "languages": "all"
            },
            "note": "Use recycled wrapping paper."
        }
    ],
    "occasion": "Christmas",
    "show_last_updated": true,
    "comment": "A comment",
    "not_wanted": [
        "socks"
    ],
    "_last_updated": "TODAY"
}""".replace("TODAY", date.today().isoformat())
    assert wishlist_to_json(wishlist) == wishlist_as_json
