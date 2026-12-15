# План: карточка Kayron (czn-cards)
Модель-исполнитель: Muse Ember 1.1 (Freebuff Code, бесплатный список) — тест-драйв 15.12.2026. Раньше на этой задаче пробовали Beam 1.0 и Solar Pro 4 — не справились; записать для сравнения.

## Цель
Довести Kayron_Profile.json до эталонного качества, сверяя с эталонными карточками Ogi.

## Распределение источников (проверено браузером 15.12.2026)
- Miraheze https://czn.miraheze.org/wiki/Kayron — Species Human, Gender Male, Birthday Dec 31, Gift Hidden Card, Affiliation Wanderer, сейю JP Shinichiro Miki / KR Jaeheon Jeong / CN Chen Runqiu, Game Description (характер/покой/Брия), Ego Manifestation (Sleeping/Awakening/Vivid/Inner/Complete/Liberated Memory), Gifts (Hidden Card, Heartfelt Guitar Pick, Excellent Merit Badge, Handmade Wooden Doll).
- Miraheze /wiki/Kayron/voice — реплики для манеры речи: тихо, надменно-отстранённо, «не занимаюсь пустыми разговорами», чтение земных мифов, афоризмы о пустоте и покое.
- Miraheze /wiki/Kayron/counseling — Diagnosis: Memory loss with episodes of violent escalation; сцена «Crack in the Void» — терял рассудок и был заключён устройством; «Unstable Balance» — всё ещё признаки бешенства; «Oblivion of the Superhuman» — не помнит прошлого.
- Miraheze /wiki/Kayron/town_visits — сцены с Капитаном: «True Rest», «How to Stop Thinking», «City» (дорога привела), «How I See Kayron», «Missions», «Kayron and Books», «Fatigue» — основа приветствий и лорбука.
- Game8 https://game8.co/games/Chaos-Zero-Nightmare/archives/560113 — Type Psionic, Faction Wanderer, Rarity 5★, Attribute Void, статы (Atk 150, Def 50, HP 85, Crit 3%/125%), карты Elimination, Sphere, Echo of Futility, Brand of Annihilation, Black Hole, Oath of Vanity, Echoes of True Abyss, Ego Skill Rift of Nothingness, Potential, Ego Manifestation, Gift «Void» (ошибочно — название атрибута, брать Hidden Card с Miraheze), VA JP.
- TV Tropes Characters/ChaosZeroNightmare — папка Kayron есть в составе, но в мобильном рендере не раскрылась; запасной источник по тропам, проверить позже при необходимости.
- Lore_Archive/Wanderer — страница отдала описание Ironrain (проверить/не использовать до уточнения); мир и фракции — из Miraheze Lore_Archive и Game8 archives/561426.

## Поля карточки и откуда
- description — Miraheze Game Description (перевод) 400–500 знаков.
- firstMessage (5 сцен 1400–1800) — Miraheze town_visits + voice + counseling.
- systemPrompt (2400–3200, реакции без правил формата) — Miraheze voice/counseling/town_visits + Game8 карты/статы.
- lorebook (3–5 записей) — Miraheze (характер, покой/память, Брия, Counseling, Капитан) + Wanderer; без стат-дампа и без латинских названий карт.
- profile.* — Miraheze + Game8; пустые факты — «не указан».
- tags — только эталонный набор (TAVERN/ROOT/Multiple Greetings).
- index.html role/personality/quote — через tools/sync_index.py после текста.
- avatar/id/name/reminderMessage — не трогать.

## Части для агента (каждая — отдельная отправка, один коммит)
1. assistant-файл sources-kayron.json (собираю я, прикладываю к части 1) → `python3 tools/assemble.py Kayron sources-kayron.json` для description + profile + userOverride + tags.
2. firstMessage (5 сцен) через тот же assemble.py; проверка check_cards + check_quality.
3. systemPrompt через assemble.py; проверка.
4. lorebook (3–5 записей) через assemble.py; проверка.
5. `python3 tools/sync_index.py` отдельным коммитом; финальный `check_cards.py` и `check_quality.py cards/Kayron_Profile.json`; вывод обязателен.

## Запреты агенту
- Сеть не трогать, текст не придумывать, брать только из sources-kayron.json.
- Не менять id, name, avatar, reminderMessage, структуру v2, другие карточки, index.html вручную.
- Не батчить; файл не перезаписывать целиком; проверки в конце каждого шага.

## Приёмка
- check_cards.py: ALL CHECKS PASSED, exit 0.
- check_quality.py Kayron: PASS (или явно перечисленные остатки, согласованные с Ogi).
- Сверка с эталонами: длины, каомодзи, мысли в бэктиках, отсутствие Game8/стат-дампа, латиница только имя/URL.
- Сравнение с эталонной карточкой (Haru/Mei Lin/… по выбору Ogi): описание, 5 сцен, systemPrompt, лорбук.

## Заметка в memory.md на время работ
> Сейчас идёт сборка карточки Kayron. План: docs/plan-kayron.md. Шаги: 1) описание → 2) приветствия → 3) systemPrompt → 4) лорбук → 5) каталог и проверка. После завершения удалить.
