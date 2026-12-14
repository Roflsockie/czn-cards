# Шаблон задачи на карточку

Восстановлен 2026-12-14 из рабочих задач, по которым карточки вышли правильными (Fei, Nine — OpenCode на ПК, Token Harbor MiMo 2.6; Fei — отдельная сессия). Задачу агенту писать по-английски, одним сообщением, источники прикладывать файлом.

## Что прикладывать

Файл `sources-<имя>.md`: выписка из трёх источников, снятая браузером:

- TV Tropes — характер, странности, Trauma Code, отношение к Капитану.
- NamuWiki — био, фракция, раса, день рождения, подарки, сейю, манера речи.
- Game8 — класс, атрибут, редкость, названия умений и карт.

У каждой выписки — URL страницы. Агент сеть не трогает вообще.

## Текст задачи

```
Next card: <Имя>. The sources are attached, so do not use the network at all.
Attachment: `sources-<имя>.md` — real text from TV Tropes, NamuWiki and Game8, taken through a browser.

Facts you must keep: <пол, редкость, фракция, раса, класс, атрибут, день рождения, подарок, сейю — по одной строке>.

Edit only `cards/<Имя>_Profile.json`. Keep `id`, `name`, `avatar`, `reminderMessage` (194 characters) and the v2 structure untouched.

Write in Russian, in the voice of the character from the sources. No Latin except the name in brackets on first mention and URLs. No template phrases: every scene is built from this character's own facts.

- `description`: 400–500 characters.
- `firstMessage`: five different scenes, 1400–1800 characters in total, each thought on one line in backticks, kaomoji on a new line.
- `systemPrompt`: 2400–3200 characters, reactions only, no format rules.
- `lorebook`: 3–5 entries with keys, facts from the sources only.

If a fact is not in the attachment, write `не указан` instead of guessing.

Check: run `python3 tools/check_cards.py` and paste the last 10 lines. Then run `grep -o '[A-Za-z]' cards/<Имя>_Profile.json | wc -l` and paste the number.

Report: what changed, check output, Latin count, commit sha, and which source URL each field came from.
```

## Почему именно так

- Источники вложением: агент не тратит шаги на сеть и не получает 403 от Game8 и TV Tropes.
- Одна карточка за сообщение: пачка даёт шаблонный текст.
- Явные числа: без них модель пишет по три слова на поле.
- Требование вывода проверки: слова «сделал» без вывода не принимаются.
