Only `tools/avatars_faces.json` may be used as the source of avatar links: its keys are character names and its values are full CDN URLs. The files `tools/avatars.json` and `tools/avatars_ok.json` are old copies kept for reference only and must not be used.

# Card pipeline

The split is fixed: the cloud assistant reads the sources in a browser and
writes the text; the phone agent runs the scripts, validates the card and
pushes it. The agent does not invent text and does not browse for lore in this
pipeline.

## Files

| Script | What it does |
|---|---|
| `tools/make_blank.py <Name>` | Creates `cards/<Name>_Profile.json` from `cards/Haru_Profile.json`: same keys and order, empty text, exact `reminderMessage`, avatar from `avatars_faces.json`. Refuses an existing file unless `--force`. |
| `tools/assemble.py <Name> <sources.json>` | Writes the assistant's text into the card field by field. Never touches `id`, `name`, `avatar`, `reminderMessage`. Re-parses the file after every field and runs `check_cards.py` at the end. |
| `tools/check_cards.py` | Structure: key order, avatar, reminder length, 5 greetings, 3–5 lorebook entries, index and docs rows. |
| `tools/check_quality.py [file...]` | Text gate: lengths, 5 distinct openings, kaomoji, thoughts in backticks, lorebook copying the description, Game8/stat-dump markers, Latin outside names/URLs, Latin tags. |
| `tools/sync_index.py [--check]` | Rewrites `role`, `personality`, `quote` in `index.html` from the card files. `--check` only reports. |

## Order for one card

```bash
python3 tools/make_blank.py Kayron                 # only for a new card
python3 tools/assemble.py Kayron sources-kayron.json
python3 tools/check_cards.py
python3 tools/check_quality.py cards/Kayron_Profile.json
python3 tools/sync_index.py --check                # look first
python3 tools/sync_index.py                        # separate commit
```

A new card also needs a row in `index.html` (`CZN_CARDS`) and in
`docs/characters.md`; `check_cards.py` fails until both exist. `sync_index.py`
only updates an entry that already exists.

## `sources-<name>.json` schema

The assistant produces this file from the pages it read. All keys are
optional, but at least one field must be present. Unknown keys are rejected on
purpose, so a typo (`descripton`) fails instead of being ignored.

```json
{
  "description": "400-500 characters",
  "systemPrompt": "[Character(...)] block, 2400-3200 characters",
  "systemNoteDesc": "",
  "firstMessage": ["opening 1", "opening 2", "opening 3", "opening 4", "opening 5"],
  "profile": {
    "age": "",
    "gender": "Female",
    "appearance": "text",
    "personality": "text",
    "background": "text",
    "scenario": "text",
    "systemNote": ""
  },
  "lorebook": [
    {"name": "entry name", "keys": ["keyword"], "content": "text",
     "priority": 10, "constant": true}
  ],
  "userOverride": {"description": "how the Captain is described for this card"},
  "tags": ["tag"]
}
```

`lorebook` ids are generated as `lore_<card timestamp>_<index>`. Missing
lorebook fields are copied from the existing entry. The first five greetings
must be five different scenes; `check_quality.py` measures them.

## What the agent must not do

- Do not edit `id`, `name`, `avatar`, `reminderMessage`.
- Do not add facts that are absent from `sources-<name>.json`: write
  `не указан` or leave the field empty.
- Do not batch cards: one card, one commit.
- Do not apply `sync_index.py` changes together with card text; keep the
  catalog update separate.
