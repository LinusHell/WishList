import json
import os
import tempfile
from dataclasses import asdict
from datetime import date
from pathlib import Path

from wishlist_organiser.wishlist.owner import Owner
from wishlist_organiser.wishlist.wish import Priority, Wish
from wishlist_organiser.wishlist.wishlist import WishList


def save_wishlist(name: str, path: Path, wishlist: WishList, overwrite: bool = False):
    full_path = path / name

    if overwrite:
        if not full_path.exists():
            raise FileNotFoundError(f"Couldn't overwrite {name}: File does not exist.")
        if not full_path.is_file():
            raise IsADirectoryError(
                f"Couldn't overwrite {name}: Path points to a directory."
            )

        with tempfile.NamedTemporaryFile(
            "w", dir=path, delete=False, encoding="utf-8"
        ) as tmp:
            tmp.write(wishlist_to_json(wishlist))
            temp_name = tmp.name
        os.replace(temp_name, full_path)

    if not overwrite:
        if full_path.is_file():
            raise FileExistsError(f"Couldn't save {name}: File already exists.")
            return
        if full_path.exists():
            raise FileExistsError(
                f"Couldn't save {name}: Object with that name already exists."
            )
        with open(full_path, "x", encoding="utf-8") as f:
            f.write(wishlist_to_json(wishlist))


def wishlist_to_json(wishlist: WishList) -> str:
    return json.dumps(
        wishlist, indent=4, default=wishlist_to_json_serialiser, ensure_ascii=False
    )


def wishlist_to_json_serialiser(obj):
    match obj:
        case date():
            return obj.isoformat()
        case WishList():
            return asdict(obj)
        case Owner():
            return asdict(obj)
        case Wish():
            return asdict(obj)
        case Priority():
            return obj.value
        case _:
            raise TypeError(f"Unexpected type when serialising {obj} to json.")
