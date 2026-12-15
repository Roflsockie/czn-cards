#!/usr/bin/env python3
"""Create an empty v2 card skeleton for a character.

Usage:
    python3 tools/make_blank.py Kayron [--force]

The file is built from cards/Haru_Profile.json: the same top-level keys, the
same data key order, the exact reminderMessage value. Only id, name, avatar
and lastModified are filled; every text field is empty. The avatar must exist
in tools/avatars_faces.json (keys are both English and Russian names).

Refuses to overwrite an existing card unless --force is given.
Prints the path of the created file.
"""
import argparse
import copy
import json
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARDS_DIR = os.path.join(ROOT, "cards")
TEMPLATE_PATH = os.path.join(CARDS_DIR, "Haru_Profile.json")
FACES_PATH = os.path.join(ROOT, "tools", "avatars_faces.json")


def cyrillic(text):
    return any("\u0400" <= ch <= "\u04FF" for ch in text)


def display_name(name, faces):
    """Russian key that points to the same avatar, else the English name."""
    url = faces[name]
    for key, value in faces.items():
        if key != name and value == url and cyrillic(key):
            return key
    return name


def empty_lorebook(ms):
    entry = {
        "id": "",
        "name": "",
        "keys": [],
        "content": "",
        "priority": 10,
        "constant": True,
        "vectorized": False,
        "enabled": True,
        "excludeRecursion": False,
        "scanDepth": None,
        "keyEmbedding": None,
    }
    result = {}
    for index in range(3):
        item = copy.deepcopy(entry)
        item["id"] = f"lore_{ms}_{index}"
        result[item["id"]] = item
    return result


def build(name, faces):
    with open(TEMPLATE_PATH, encoding="utf-8") as handle:
        template = json.load(handle)

    ms = int(time.time() * 1000)
    data = copy.deepcopy(template["data"])
    shown = display_name(name, faces)

    data["id"] = f"char_imported_{ms}"
    data["name"] = shown
    data["avatar"] = faces[name]
    data["description"] = ""
    data["systemPrompt"] = ""
    data["systemNoteDesc"] = ""
    data["profile"] = {
        "name": shown,
        "age": "",
        "gender": "",
        "appearance": "",
        "personality": "",
        "background": "",
        "scenario": "",
        "systemNote": "",
    }
    data["firstMessage"] = ["", "", "", "", ""]
    data["imagePrefix"] = ""
    data["visualMap"] = ""
    data["userOverride"] = {"name": "Капитан", "description": "", "avatar": None}
    data["preInstruction"] = "roleplay"
    data["chatBackground"] = ""
    data["bgBlur"] = "0"
    data["bgOpacity"] = "1"
    data["lorebook"] = empty_lorebook(ms)
    data["tags"] = []
    data["npcs"] = {}
    data["lastModified"] = ms
    data["customSections"] = []
    data["exampleDialogue"] = []

    return {"type": template["type"], "version": template["version"], "data": data}


def main():
    parser = argparse.ArgumentParser(description="Create an empty CZN card skeleton.")
    parser.add_argument("name", help="character name as in tools/avatars_faces.json (English key)")
    parser.add_argument("--force", action="store_true", help="overwrite an existing card")
    args = parser.parse_args()

    try:
        with open(FACES_PATH, encoding="utf-8") as handle:
            faces = json.load(handle)
    except Exception as exc:
        print(f"ERROR: cannot load {FACES_PATH}: {exc}")
        return 1

    if args.name not in faces:
        print(f"ERROR: {args.name!r} is not in tools/avatars_faces.json")
        print("Known names: " + ", ".join(sorted(faces)))
        return 1

    path = os.path.join(CARDS_DIR, f"{args.name}_Profile.json")
    if os.path.exists(path) and not args.force:
        print(f"ERROR: {path} already exists (use --force to overwrite)")
        return 1

    card = build(args.name, faces)
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(card, handle, ensure_ascii=False, separators=(",", ":"))

    print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
