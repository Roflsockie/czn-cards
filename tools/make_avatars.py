#!/usr/bin/env python3
"""Build avatar PNGs from tools/avatars.json and update CZN card avatar fields."""

import json
import os
import re
from io import BytesIO
from pathlib import Path

import requests
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
AVATARS_JSON = ROOT / "tools" / "avatars.json"
AVATARS_DIR = ROOT / "avatars"
CARDS_DIR = ROOT / "cards"
PAGES_BASE = "https://roflsockie.github.io/czn-cards/avatars"
MAX_BYTES = 250 * 1024


def crop_head_square(img):
    w, h = img.size
    x0 = int(w * 0.05)
    x1 = int(w * 0.95)
    y0 = int(h * 0.04)
    y1 = y0 + int(h * 0.46)
    cropped = img.crop((x0, y0, x1, y1))
    cw, ch = cropped.size
    side = min(cw, ch)
    left = (cw - side) // 2
    top = (ch - side) // 2
    square = cropped.crop((left, top, left + side, top + side))
    return square.resize((512, 512), Image.LANCZOS)


def save_png(img, path):
    img.save(path, format="PNG", optimize=True, compress_level=9)
    if path.stat().st_size > MAX_BYTES:
        # Optimize further: quantize to a 256-color palette.
        try:
            q = img.quantize(colors=256, method=2)
            q.save(path, format="PNG", optimize=True, compress_level=9)
        except Exception:
            pass
    if path.stat().st_size > MAX_BYTES:
        # Last resort: try 128 colors.
        try:
            q = img.quantize(colors=128, method=2)
            q.save(path, format="PNG", optimize=True, compress_level=9)
        except Exception:
            pass


def candidate_names(card_path, data):
    names = []
    if isinstance(data.get("name"), str):
        names.append(data["name"])
    stem = card_path.stem
    if stem.endswith("_Profile"):
        stem = stem[: -len("_Profile")]
    names.append(stem.replace("_", " "))
    names.append(stem)
    return names


def main():
    with open(AVATARS_JSON, encoding="utf-8") as f:
        avatars = json.load(f)

    AVATARS_DIR.mkdir(parents=True, exist_ok=True)

    # Download + process every portrait in the map.
    for name, url in avatars.items():
        out_name = name.replace(" ", "_") + ".png"
        out_path = AVATARS_DIR / out_name
        resp = requests.get(url, timeout=60)
        resp.raise_for_status()
        img = Image.open(BytesIO(resp.content)).convert("RGBA")
        square = crop_head_square(img)
        save_png(square, out_path)

    # Update card avatar fields.
    rows = []
    for card_path in sorted(CARDS_DIR.glob("*.json")):
        with open(card_path, encoding="utf-8") as f:
            text = f.read()
        data = json.loads(text)["data"]

        key = None
        for cand in candidate_names(card_path, data):
            if cand in avatars:
                key = cand
                break
        if key is None:
            continue

        out_name = key.replace(" ", "_") + ".png"
        out_path = AVATARS_DIR / out_name
        current = data.get("avatar", "")
        if isinstance(current, str) and current.startswith("http"):
            new_avatar = f"{PAGES_BASE}/{out_name}"
        else:
            new_avatar = f"avatars/{out_name}"

        # Preserve file formatting: replace the string avatar value in place.
        new_text, n = re.subn(
            r'("avatar"\s*:\s*")[^"]*(")',
            lambda m: m.group(1) + new_avatar + m.group(2),
            text,
            count=1,
        )
        if n == 0:
            # Fall back to JSON rewrite.
            obj = json.loads(text)
            obj["data"]["avatar"] = new_avatar
            new_text = json.dumps(obj, ensure_ascii=False, indent=2)
        with open(card_path, "w", encoding="utf-8") as f:
            f.write(new_text)

        rows.append((card_path.name, key, avatars[key], f"avatars/{out_name}", out_path.stat().st_size))

    # Print table.
    print(f"{'card file':<28}{'character':<12}{'source URL':<72}{'output path':<24}{'size (bytes)':>12}")
    print("-" * 148)
    for card_file, char, url, out, size in rows:
        print(f"{card_file:<28}{char:<12}{url:<72}{out:<24}{size:>12}")
    print(f"\nUpdated {len(rows)} cards.")


if __name__ == "__main__":
    main()
