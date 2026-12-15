# Статус 41 карточки

Статус — стадия доработки по качеству, а не наличие файла: все 41 карточка уже
лежат в `cards/`, каталоге и запушены. Порядок — из плана: сначала самые
машинные, эталонные последними.

## Команды

```bash
python3 tools/make_blank.py <Name>                 # только для новой карточки
python3 tools/assemble.py <Name> sources-<name>.json
python3 tools/check_cards.py                       # структура
python3 tools/check_quality.py cards/<Name>_Profile.json
python3 tools/sync_index.py --check                # посмотреть разницу каталога
python3 tools/sync_index.py                        # применить отдельным коммитом
```

Схема `sources-<name>.json` — в `tools/README.md`. Для новой карточки нужны
ещё строка в `CZN_CARDS` (`index.html`) и строка в `docs/characters.md`, иначе
`check_cards.py` не пройдёт.

Стадии: `todo` → `sources` → `text` → `checked` → `pushed` (pushed = коммит
карточки в `main`).

## Итог текстового гейта (15.12.2026)

`python3 tools/check_quality.py`: **41 карточка, 41 FAIL, 0 PASS**, exit 1.
Это ожидаемо: гейт включает пороги из `docs/TASK-TEMPLATE.md` (400–500 /
1400–1800 / 2400–3200), которым не соответствуют даже эталонные карточки.

Сколько карточек задето каждым правилом:

| Правило | Карточек | Замечаний |
|---|---:|---:|
| `fm` — длина/5 разных открытий/каомодзи/мысль в бэктиках | 38 | 86 |
| `desc` — 400–500 знаков | 36 | 36 |
| `game8` — «Game8» или «в материалах» | 34 | 34 |
| `lb` — 3–5 записей, не пересказ `description`, не стат-дамп | 32 | 43 |
| `sp` — 2400–3200 знаков | 30 | 30 |
| `latin` — латиница вне имён/URL/терминов из `systemPrompt` | 23 | 23 |
| `tags` — латиница вне эталонного набора `TAVERN/ROOT/Multiple Greetings` | 14 | 14 |

## Таблица

| # | Карточка | Группа | Статус | Гейт | Правила |
|---:|---|---|---|---|---|
| 1 | Cassius | stat-dump | todo | FAIL | desc, fm, sp, lb, game8, latin, tags |
| 2 | Chizuru | stat-dump | todo | FAIL | desc, fm, sp, lb, game8, latin, tags |
| 3 | Diana | stat-dump | todo | FAIL | desc, fm, sp, lb, game8, latin, tags |
| 4 | Kayron | stat-dump | todo | FAIL | desc, fm, sp, lb, game8, latin, tags |
| 5 | Narja | stat-dump | todo | FAIL | fm, sp, lb, game8, latin, tags |
| 6 | Olga | stat-dump | todo | FAIL | desc, fm, sp, lb, game8, latin, tags |
| 7 | Orlea | stat-dump | todo | FAIL | desc, fm, sp, lb, game8, latin, tags |
| 8 | Rin | stat-dump | todo | FAIL | desc, fm, sp, lb, game8, latin, tags |
| 9 | Rossweisse | stat-dump | todo | FAIL | desc, fm, sp, lb, game8, latin, tags |
| 10 | Selena | stat-dump | todo | FAIL | desc, fm, sp, lb, game8, latin |
| 11 | Tiphera | stat-dump | todo | FAIL | desc, fm, sp, lb, game8, latin, tags |
| 12 | Heidemarie | template | todo | FAIL | desc, fm, sp, lb, game8 |
| 13 | Hilde | template | todo | FAIL | desc, fm, sp, lb, game8 |
| 14 | Hugo | template | todo | FAIL | desc, fm, sp, lb, game8 |
| 15 | Lucas | template | todo | FAIL | desc, fm, sp, game8 |
| 16 | Magna | template | todo | FAIL | desc, fm, sp, lb, game8 |
| 17 | Maribell | template | todo | FAIL | desc, fm, sp, lb, game8, latin |
| 18 | Mika | template | todo | FAIL | desc, fm, sp, lb, game8 |
| 19 | Nia | template | todo | FAIL | desc, fm, sp, lb, game8, latin |
| 20 | Rei | template | todo | FAIL | desc, fm, sp, lb, game8 |
| 21 | Renoa | template | todo | FAIL | desc, fm, sp, lb, game8, latin |
| 22 | Sereniel | template | todo | FAIL | desc, fm, sp, lb, game8 |
| 23 | Tenebria | template | todo | FAIL | desc, fm, sp, lb, game8 |
| 24 | Tressa | template | todo | FAIL | desc, fm, sp, game8 |
| 25 | Yuki | template | todo | FAIL | desc, fm, lb, game8, latin |
| 26 | Adelheid | greetings-only | sources | FAIL | desc, fm, sp, lb, game8, latin |
| 27 | Amir | greetings-only | sources | FAIL | desc, fm, sp, lb, game8, latin |
| 28 | Anika | greetings-only | sources | FAIL | desc, fm, sp, lb, game8 |
| 29 | Arabella | greetings-only | sources | FAIL | desc, fm, sp, lb, game8, latin |
| 30 | Beryl | greetings-only | sources | FAIL | desc, fm, sp, lb, game8, latin |
| 31 | Dahlia | rewritten | text | FAIL | lb, game8, latin, tags |
| 32 | Fei | rewritten | text | FAIL | lb, tags |
| 33 | Nine | rewritten | text | FAIL | fm, lb, tags |
| 34 | Owen | rewritten | text | FAIL | sp, lb, game8, latin, tags |
| 35 | Haru | reference | checked | FAIL | desc, fm |
| 36 | Blazebell | reference | checked | FAIL | desc, fm |
| 37 | Rita | reference | checked | FAIL | desc, fm |
| 38 | Luke | reference | checked | FAIL | desc, fm |
| 39 | Veronica | reference | checked | FAIL | desc, fm, latin |
| 40 | Khalipe | reference | checked | FAIL | desc, fm, game8, latin |
| 41 | Mei Lin | reference | checked | FAIL | desc, fm, game8 |

## Что это значит по группам

- **11 stat-dump** — самый тяжёлый шаблон: стат-дамп в лорбуке, латинские теги,
  «Game8» в тексте. Начинать с них.
- **14 template** — та же структура, но без части маркеров; объём текста
  (desc 119–290, fm 494–731) далёк от порогов.
- **5 greetings-only** — приветствия переписаны 14.12, но `description` и
  `systemPrompt` остались шаблонными.
- **4 rewritten** — единственные, кто проходит пороги длины; остались лорбук,
  теги и латиница (у Fei — только `lb` и `tags`).
- **7 reference** — по тексту лучше всех, но `description` 173–238 и
  `firstMessage` 712–1693 не дотягивают до 400–500 / 1400–1800. Решение, менять
  ли эталон под эти пороги или снизить порог, — отдельный вопрос, не часть
  этого пайплайна.
