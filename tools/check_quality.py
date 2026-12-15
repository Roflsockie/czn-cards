#!/usr/bin/env python3
"""Text quality gate for CZN cards.

Usage:
    python3 tools/check_quality.py            # all cards
    python3 tools/check_quality.py cards/Fei_Profile.json

Structure is checked by tools/check_cards.py; this script checks the text:
description 400-500 chars, firstMessage 1400-1800 chars in 5 distinct
openings, systemPrompt 2400-3200 chars, 3-5 lorebook entries that do not
repeat the description, no Game8/stat-dump markers, a kaomoji and a thought in
backticks in firstMessage, Latin letters only in names/URLs/declared game
terms, and no Latin tags outside the reference convention.

Exit code 1 if any card fails.
"""
import argparse
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARDS_DIR = os.path.join(ROOT, "cards")

DESC_RANGE = (400, 500)
FM_RANGE = (1400, 1800)
SP_RANGE = (2400, 3200)
LB_RANGE = (3, 5)
REFERENCE_TAGS = ["TAVERN", "ROOT", "Multiple Greetings"]

KAOMOJI = re.compile(r"[（(][^()（）\n]{0,30}[‿ω∀≧≦´`｡•ᵕ¬＾▽ㅅᴗㅠㅜ][^()（）\n]{0,30}[)）]")
THOUGHT = re.compile(r"`[^`\n]+`")
LATIN_WORD = re.compile(r"[A-Za-z][A-Za-z'’\-]*")
URL = re.compile(r"https?://\S+")
STAT_DUMP = re.compile(r"(?:Раса|Редкость|Атрибут|Класс|День рождения|Подарок|Возраст|Пол|Вид)\s*—")
GAME8 = re.compile(r"Game8|в материалах")


def normalize(text):
    return re.sub(r"\s+", " ", text.lower()).strip()


def allowed_terms(data, stem):
    """Latin names the card itself declares: aliases, skills, class, etc."""
    terms = {stem}
    prompt = data.get("systemPrompt", "")
    for quoted in re.findall(r'"([^"]*)"', prompt):
        for word in LATIN_WORD.findall(quoted):
            terms.add(word)
    return {word.lower() for word in terms}


def latin_outside(text, allowed):
    stripped = URL.sub(" ", text)
    words = LATIN_WORD.findall(stripped)
    return [word for word in words if word.lower() not in allowed]


def check_card(path):
    name = os.path.basename(path)
    problems = []
    try:
        with open(path, encoding="utf-8") as handle:
            card = json.load(handle)
        data = card["data"]
    except Exception as exc:
        return name, [("json", f"invalid card JSON: {exc}")], {}

    desc = data.get("description") or ""
    system = data.get("systemPrompt") or ""
    greetings = data.get("firstMessage") or []
    lorebook = data.get("lorebook") or {}
    tags = data.get("tags") or []
    stem = name.replace("_Profile.json", "")

    fm_total = sum(len(item) for item in greetings) if isinstance(greetings, list) else 0
    metrics = {
        "desc": len(desc),
        "fm": fm_total,
        "fm_items": len(greetings) if isinstance(greetings, list) else 0,
        "sp": len(system),
        "lb": len(lorebook) if isinstance(lorebook, dict) else 0,
    }

    if not desc.strip():
        problems.append(("desc", "description is empty"))
    elif not (DESC_RANGE[0] <= len(desc) <= DESC_RANGE[1]):
        problems.append(("desc", f"description {len(desc)} chars, need {DESC_RANGE[0]}-{DESC_RANGE[1]}"))

    if not isinstance(greetings, list) or len(greetings) != 5:
        problems.append(("fm", "firstMessage must be a list of 5 openings"))
    else:
        if not (FM_RANGE[0] <= fm_total <= FM_RANGE[1]):
            problems.append(("fm", f"firstMessage {fm_total} chars, need {FM_RANGE[0]}-{FM_RANGE[1]}"))
        empties = sum(1 for item in greetings if not item.strip())
        if empties:
            problems.append(("fm", f"firstMessage has {empties} empty opening(s)"))
        openings = [re.sub(r"\s+", " ", item.strip())[:60] for item in greetings if item.strip()]
        if len(set(openings)) < 5:
            problems.append(("fm", f"firstMessage has {len(set(openings))} distinct openings, need 5"))
        joined = "\n".join(greetings)
        if not KAOMOJI.search(joined):
            problems.append(("fm", "no kaomoji in firstMessage"))
        if not THOUGHT.search(joined):
            problems.append(("fm", "no thought in backticks in firstMessage"))

    if not system.strip():
        problems.append(("sp", "systemPrompt is empty"))
    elif not (SP_RANGE[0] <= len(system) <= SP_RANGE[1]):
        problems.append(("sp", f"systemPrompt {len(system)} chars, need {SP_RANGE[0]}-{SP_RANGE[1]}"))

    if not isinstance(lorebook, dict) or not (LB_RANGE[0] <= len(lorebook) <= LB_RANGE[1]):
        problems.append(("lb", f"lorebook {len(lorebook) if isinstance(lorebook, dict) else 0} entries, "
                               f"need {LB_RANGE[0]}-{LB_RANGE[1]}"))
    else:
        entries = list(lorebook.values())
        empty = sum(1 for entry in entries if not (entry.get("content") or "").strip())
        if empty:
            problems.append(("lb", f"lorebook has {empty} empty entry/entries"))
        desc_norm = normalize(desc)
        if len(desc_norm) >= 60:
            for entry in entries:
                content = normalize(entry.get("content") or "")
                if any(desc_norm[i:i + 60] in content for i in range(len(desc_norm) - 59)):
                    problems.append(("lb", "lorebook repeats the description"))
                    break
        first_content = (entries[0].get("content") or "") if entries else ""
        if len(STAT_DUMP.findall(first_content)) >= 2:
            problems.append(("lb", "first lorebook entry is a stat dump"))

    texts = [desc, "\n".join(greetings) if isinstance(greetings, list) else ""]
    if isinstance(lorebook, dict):
        texts += [entry.get("content") or "" for entry in lorebook.values()]
    if any(GAME8.search(text) for text in texts + [system]):
        problems.append(("game8", "contains Game8/stat-dump marker"))

    allowed = allowed_terms(data, stem)
    latin = []
    for text in texts:
        latin += latin_outside(text, allowed)
    if latin:
        sample = ", ".join(dict.fromkeys(latin))
        problems.append(("latin", f"{len(latin)} Latin word(s) outside names/URLs: {sample[:80]}"))

    if tags != REFERENCE_TAGS:
        bad_tags = [tag for tag in tags if LATIN_WORD.search(tag)]
        if bad_tags:
            problems.append(("tags", f"Latin tags outside the reference convention: {', '.join(bad_tags)}"))

    return name, problems, metrics


def main():
    parser = argparse.ArgumentParser(description="Check CZN card text quality.")
    parser.add_argument("files", nargs="*", help="card files; default is all cards/*.json")
    args = parser.parse_args()

    paths = args.files or sorted(glob.glob(os.path.join(CARDS_DIR, "*.json")))
    if not paths:
        print("ERROR: no card files found")
        return 1

    rule_counts = {}
    failed = 0
    for path in paths:
        name, problems, metrics = check_card(path)
        if problems:
            failed += 1
            status = "FAIL"
        else:
            status = "PASS"
        print(f"{status} {name} | desc {metrics.get('desc', '?')} | "
              f"fm {metrics.get('fm', '?')}/{metrics.get('fm_items', '?')} | "
              f"sp {metrics.get('sp', '?')} | lb {metrics.get('lb', '?')}")
        for rule, problem in problems:
            print(f"     - [{rule}] {problem}")
            rule_counts[rule] = rule_counts.get(rule, 0) + 1

    print(f"\n{len(paths)} card(s), {failed} failed, {len(paths) - failed} passed")
    if rule_counts:
        print("Most common failing rules:")
        for rule, count in sorted(rule_counts.items(), key=lambda item: (-item[1], item[0])):
            print(f"  {count:2}  {rule}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
