#!/usr/bin/env python3
"""Checker for CZN character cards. Exit 0 if all pass, 1 if any problem."""
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARDS_DIR = os.path.join(ROOT, "cards")
TOOLS_DIR = os.path.join(ROOT, "tools")
FACES_PATH = os.path.join(TOOLS_DIR, "avatars_faces.json")
HARU_PATH = os.path.join(CARDS_DIR, "Haru_Profile.json")
INDEX_PATH = os.path.join(ROOT, "index.html")
DOCS_PATH = os.path.join(ROOT, "docs", "characters.md")

problems = []          # list of (file, field, message)
per_file_problems = {} # file -> list of messages


def add_problem(file, field, message):
    problems.append((file, field, message))
    per_file_problems.setdefault(file, []).append((field, message))


def main():
    # Reference: Haru card
    try:
        with open(HARU_PATH, encoding="utf-8") as f:
            haru_raw = f.read()
        haru = json.loads(haru_raw)
    except Exception as e:
        print(f"ERROR: cannot load reference card {HARU_PATH}: {e}")
        sys.exit(1)
    haru_data_keys = list(haru["data"].keys())
    ref_reminder = haru["data"]["reminderMessage"]
    if len(ref_reminder) != 194:
        print(f"WARNING: reference reminderMessage length is {len(ref_reminder)}, expected 194")

    # Avatars faces
    try:
        with open(FACES_PATH, encoding="utf-8") as f:
            faces = json.load(f)
    except Exception as e:
        print(f"ERROR: cannot load {FACES_PATH}: {e}")
        sys.exit(1)

    card_paths = sorted(glob.glob(os.path.join(CARDS_DIR, "*.json")))
    card_files = [os.path.basename(p) for p in card_paths]

    card_info = []  # list of dicts: file, name, avatar

    for path in card_paths:
        rel = os.path.relpath(path, ROOT)
        fname = os.path.basename(path)

        # 1. JSON parses
        try:
            with open(path, encoding="utf-8") as f:
                raw = f.read()
            obj = json.loads(raw)
        except Exception as e:
            add_problem(rel, "(root)", f"invalid JSON: {e}")
            continue

        if not isinstance(obj, dict) or "data" not in obj or not isinstance(obj["data"], dict):
            add_problem(rel, "data", "missing or invalid 'data' object")
            continue
        data = obj["data"]

        # key order and names inside data match Haru
        if list(data.keys()) != haru_data_keys:
            add_problem(rel, "data", "key order/names do not match cards/Haru_Profile.json")

        name = data.get("name")
        avatar = data.get("avatar")

        # 2. avatar from avatars_faces.json, exact match
        if name not in faces:
            add_problem(rel, "data.name", f"no entry in tools/avatars_faces.json for {name!r}")
        else:
            expected = faces[name]
            if avatar != expected:
                add_problem(rel, "data.avatar", f"does not equal avatars_faces.json URL (expected {expected!r})")
            if not (isinstance(avatar, str)
                    and avatar.startswith("https://cdn.czndecksmeta.com/face/character/face_character_")
                    and avatar.endswith(".webp")):
                add_problem(rel, "data.avatar", "not a valid face CDN URL (no local files, no other domains)")

        # 3. reminderMessage exact
        rm = data.get("reminderMessage")
        if rm != ref_reminder:
            add_problem(rel, "data.reminderMessage",
                        f"does not equal reference format line (length {len(rm) if isinstance(rm, str) else '?'})")
        if not (isinstance(rm, str) and len(rm) == 194):
            add_problem(rel, "data.reminderMessage",
                        f"length is {len(rm) if isinstance(rm, str) else '?'}, expected 194")

        # 4. systemPrompt must not contain "Формат:"
        sp = data.get("systemPrompt", "")
        if isinstance(sp, str) and "Формат:" in sp:
            add_problem(rel, "data.systemPrompt", 'contains "Формат:" (format rule must live only in reminderMessage)')

        # 5. firstMessage exactly 5, lorebook 3 to 5 entries
        fm = data.get("firstMessage")
        if not (isinstance(fm, list) and len(fm) == 5):
            add_problem(rel, "data.firstMessage",
                        f"expected 5 items, got {len(fm) if isinstance(fm, list) else type(fm).__name__}")
        lb = data.get("lorebook")
        if not (isinstance(lb, dict) and 3 <= len(lb) <= 5):
            add_problem(rel, "data.lorebook",
                        f"expected 3 to 5 entries, got {len(lb) if isinstance(lb, dict) else type(lb).__name__}")

        # 6. no "[Examples]" placeholder value anywhere
        def check_examples(obj, path=""):
            if isinstance(obj, str):
                st = obj.strip()
                if st == "[Examples]" or (st.startswith("[Examples]") and len(st) <= len("[Examples]") + 5):
                    add_problem(rel, path or "(value)", 'empty "[Examples]" placeholder')
            elif isinstance(obj, dict):
                for k, v in obj.items():
                    check_examples(v, f"{path}.{k}" if path else k)
            elif isinstance(obj, list):
                for i, v in enumerate(obj):
                    check_examples(v, f"{path}[{i}]")
        check_examples(obj)

        card_info.append({"file": fname, "name": name, "avatar": avatar})

    # index.html checks
    index_rel = "index.html"
    try:
        with open(INDEX_PATH, encoding="utf-8") as f:
            index_text = f.read()
    except Exception as e:
        add_problem(index_rel, "(root)", f"cannot read: {e}")
        index_text = ""

    # parse file -> avatar from CZN_CARDS
    index_map = {}
    if index_text:
        start = index_text.find("const CZN_CARDS = [")
        end = index_text.find("];", start)
        segment = index_text[start:end] if start != -1 and end != -1 else ""
        for m in re.finditer(r'id:\s*"([^"]+)"(.*?)(?=\n\s*\{\s*\n\s*id:|\Z)', segment, re.DOTALL):
            chunk = m.group(2)
            fm = re.search(r'file:\s*"([^"]+)"', chunk)
            am = re.search(r'avatar:\s*"([^"]+)"', chunk)
            if fm and am:
                index_map[fm.group(1)] = am.group(1)

    for info in card_info:
        fname = info["file"]
        cname = info["name"]
        cavatar = info["avatar"]
        # name appears in index.html
        if cname and cname not in index_text:
            add_problem(index_rel, "CZN_CARDS", f"card name {cname!r} ({fname}) not found in index.html")
        # file present
        if fname not in index_map:
            add_problem(index_rel, "CZN_CARDS", f"{fname} missing from CZN_CARDS array")
        else:
            if index_map[fname] != cavatar:
                add_problem(index_rel, "CZN_CARDS",
                            f"avatar URL in index.html for {fname} ({index_map[fname]!r}) "
                            f"!= card avatar ({cavatar!r})")

    # docs/characters.md checks
    docs_rel = "docs/characters.md"
    try:
        with open(DOCS_PATH, encoding="utf-8") as f:
            docs_text = f.read()
    except Exception as e:
        add_problem(docs_rel, "(root)", f"cannot read: {e}")
        docs_text = ""

    # count check
    m = re.search(r"Карточки в папке `cards/`: \*\*(\d+)\*\*", docs_text)
    if m:
        stated = int(m.group(1))
        if stated != len(card_files):
            add_problem(docs_rel, "Карточки в папке", f"count is {stated}, real number of files is {len(card_files)}")
    else:
        add_problem(docs_rel, "Карточки в папке", "count line not found")

    # every card marked as having one
    for info in card_info:
        fname = info["file"]
        expected_name = fname.replace("_Profile.json", "").replace("_", " ")
        # table row: | Name | ... | ✅ |
        table_ok = False
        list_ok = False
        for line in docs_text.splitlines():
            if line.strip().startswith(f"| {expected_name} |"):
                if "✅" in line:
                    table_ok = True
            if line.strip().startswith(f"- {expected_name} —"):
                if "✅" in line:
                    list_ok = True
        if not table_ok:
            add_problem(docs_rel, "table", f"{expected_name} ({fname}) is not marked as having a card")
        if not list_ok:
            add_problem(docs_rel, "faction list", f"{expected_name} ({fname}) is not marked as having a card")

    # Print summary
    for path in card_paths:
        fname = os.path.basename(path)
        rel = os.path.relpath(path, ROOT)
        if fname in [os.path.basename(p) for p in []]:
            pass
        n = len(per_file_problems.get(rel, []))
        status = "OK" if n == 0 else f"FAIL ({n} problem{'s' if n != 1 else ''})"
        print(f"{rel}: {status}")

    # index/docs summary lines
    idx_n = len([p for p in problems if p[0] == index_rel])
    docs_n = len([p for p in problems if p[0] == docs_rel])
    print(f"{index_rel}: {'OK' if idx_n == 0 else f'FAIL ({idx_n} problems)'}")
    print(f"{docs_rel}: {'OK' if docs_n == 0 else f'FAIL ({docs_n} problems)'}")

    # final problem list
    if problems:
        print("\nProblems found:")
        for file, field, msg in problems:
            print(f"  {file}: {field}: {msg}")
        print(f"\nTotal: {len(problems)} problem(s)")
        sys.exit(1)
    else:
        print("\nALL CHECKS PASSED")
        sys.exit(0)


if __name__ == "__main__":
    main()
