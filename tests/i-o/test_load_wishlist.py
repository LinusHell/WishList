import json
from datetime import date
from pathlib import Path

import pytest

from wishlist_organiser.IO.load_wishlist import dict_to_wishlist, load_wishlist
from wishlist_organiser.IO.save_wishlist import save_wishlist
from wishlist_organiser.wishlist.owner import Owner
from wishlist_organiser.wishlist.wish import Priority, Wish
from wishlist_organiser.wishlist.wishlist import WishList


@pytest.fixture
def json_wishlist():
    wstr = """\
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
    return wstr


@pytest.fixture
def json_minwishlist():
    wstr = """\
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
    return wstr


@pytest.fixture
def dict_wishlist():
    wdict = {
        "owner_info": {
            "name": "Name",
            "age": 30,
            "sizes": {"shoesize": "47.5"},
            "signature_colors": ["blue", "green"],
            "hated_colors": ["none"],
        },
        "wishes": [
            {
                "name": "Google",
                "url": "https://www.google.com/",
                "specific": True,
                "appr_price": [3320000000000],
                "priority": "low",
                "details": {"languages": "all"},
                "note": "Use recycled wrapping paper.",
            }
        ],
        "occasion": "Christmas",
        "show_last_updated": True,
        "comment": "A comment",
        "not_wanted": ["socks"],
        "_last_updated": date.today().isoformat(),
    }
    return wdict


@pytest.fixture
def dict_minwishlist():
    wdict = {
        "owner_info": {
            "name": "Max",
            "age": None,
            "sizes": {},
            "signature_colors": [],
            "hated_colors": [],
        },
        "wishes": [],
        "occasion": "",
        "show_last_updated": False,
        "comment": "",
        "not_wanted": [],
        "_last_updated": date.today().isoformat(),
    }
    return wdict


@pytest.fixture
def full_wishlist():
    w = WishList(
        owner_info=Owner(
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


@pytest.fixture
def min_wishlist():
    w = WishList(owner_info=Owner(name="Max"))
    return w


def test_dict_to_wishlist_unknown_key_WishList_level(dict_minwishlist):
    dict_minwishlist["nkey"] = "nvalue"
    with pytest.raises(TypeError, match="nkey"):
        dict_to_wishlist(dict_minwishlist)


def test_dict_to_wishlist_missing_Owner(dict_minwishlist):
    del dict_minwishlist["owner_info"]
    with pytest.raises(KeyError, match="owner_info"):
        dict_to_wishlist(dict_minwishlist)


def test_dict_to_wishlist_unknown_key_Owner_level(dict_minwishlist):
    dict_minwishlist["owner_info"]["nkey"] = "nvalue"
    with pytest.raises(TypeError, match="nkey"):
        dict_to_wishlist(dict_minwishlist)


def test_dict_to_wishlist_missing_owner_name(dict_minwishlist):
    del dict_minwishlist["owner_info"]["name"]
    with pytest.raises(KeyError, match="name"):
        dict_to_wishlist(dict_minwishlist)


def test_dict_to_wishlist_unknown_key_Wish_level(dict_minwishlist):
    dict_minwishlist["wishes"].append({"name": "name", "nkey": "nvalue"})
    with pytest.raises(TypeError, match="nkey"):
        dict_to_wishlist(dict_minwishlist)


def test_dict_to_wishlist_missing_wish_name(dict_minwishlist):
    dict_minwishlist["wishes"].append({"specific": False})
    with pytest.raises(KeyError, match="name"):
        dict_to_wishlist(dict_minwishlist)


def test_dict_to_wishlist_minimal_wishlist(dict_minwishlist):
    min_wishlist = WishList(owner_info=Owner(name="Max"))
    assert min_wishlist == dict_to_wishlist(dict_minwishlist)


def test_dict_to_wishlist_full_wishlist(dict_wishlist):
    wishlist = WishList(
        owner_info=Owner(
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
    assert wishlist == dict_to_wishlist(dict_wishlist)


def test_load_wishlist_invalid_path(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_wishlist(tmp_path / "not_existing.json")


def test_load_wishlist_not_a_file(tmp_path):
    with pytest.raises(IsADirectoryError):
        load_wishlist(tmp_path)


def test_load_wishlist_not_uft(tmp_path):
    path = tmp_path / "wishlist.json"
    path.write_bytes(b"\xff\xfe\x00")
    with pytest.raises(UnicodeDecodeError):
        load_wishlist(path)


def test_load_wishlist_no_permission(tmp_path):
    path = tmp_path / "wishlist.json"
    path.write_text("Should not be accessible", encoding="utf-8")
    Path(path).chmod(0o000)
    with pytest.raises(PermissionError):
        load_wishlist(path)


def test_load_wishlist_not_json(tmp_path):
    path = tmp_path / "wishlist.json"
    invalid_json_content = '{"key": "value"'
    with open(path, "w", encoding="utf-8") as f:
        f.write(invalid_json_content)
    with pytest.raises(json.JSONDecodeError):
        load_wishlist(path)


def test_load_wishlist_not_jsondict(tmp_path):
    path = tmp_path / "wishlist.json"
    with open(path, "w", encoding="utf-8") as f:
        json.dump('"string"', f, indent=4, ensure_ascii=False)
    with pytest.raises(TypeError, match="must be a mapping"):
        load_wishlist(path)


def test_load_wishlist_full_round_minimal(min_wishlist, tmp_path):
    name = "minimal"
    save_wishlist(name, tmp_path, min_wishlist)
    assert min_wishlist == load_wishlist(tmp_path / name)


def test_load_wishlist_full_round(full_wishlist, tmp_path):
    name = "full"
    save_wishlist(name, tmp_path, full_wishlist)
    assert full_wishlist == load_wishlist(tmp_path / name)


def test_load_wishlist_last_updated_not_overwritten(min_wishlist, tmp_path):
    min_wishlist._last_updated = date(2020, 10, 3)
    name = "changed_date"
    save_wishlist(name, tmp_path, min_wishlist)
    loaded_wishlist = load_wishlist(tmp_path / name)
    assert loaded_wishlist._last_updated == date(2020, 10, 3)


def test_load_wishlist_complete_missing(min_wishlist, json_minwishlist, tmp_path):
    path = tmp_path / "wishlist.json"
    with open(path, "w", encoding="utf-8") as f:
        f.write(json_minwishlist)
    assert load_wishlist(path) == min_wishlist
