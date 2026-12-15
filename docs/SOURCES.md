# Источники данных для карточек CZN

Правило: один вопрос — один сайт. Не читать всё подряд: открывать только тот раздел, который нужен для поля.

## 1. Лор персонажа — Miraheze, страница персонажа

- Адрес: https://czn.miraheze.org/wiki/<Имя>, например `https://czn.miraheze.org/wiki/Kayron`
- Запасной: TV Tropes `https://tvtropes.org/pmwiki/pmwiki.php/Characters/ChaosZeroNightmare`, только если у персонажа есть своя запись (у Kayron её нет).
- Оттуда: характер, манера речи, бытовые сцены. Разделы страницы: Town Visits, Counseling, Voice, Game Description.
- Идёт в: `description`, `firstMessage`, `systemPrompt`, лорбук про характер.
- Не брать отсюда: статы и умения (это раздел 2).

## 2. Характеристики и способности — Game8, страница персонажа

- Список: https://game8.co/games/Chaos-Zero-Nightmare/archives/560158
- Страница: `https://game8.co/games/Chaos-Zero-Nightmare/archives/<id>`
- Оттуда: класс, атрибут, редкость, статы, названия и эффекты карт, Potential, Manifest Ego, сейю.
- Идёт в: лорбук про бой и умения, `profile`.
- Не брать отсюда: характер и реплики (там билды и тир-листы).
- Запасной по умениям: японская вики https://nightmare.aosns.com/

## 3. Виды, фракции, категории — Lore Archive и список фракций

- Miraheze, архив лора: https://czn.miraheze.org/wiki/Lore_Archive — страницы фракций: Xera Empire, The Holy Crusaders, Terrascion, Ironrain, Peltion, Sileyma, Wanderer, SS Nightmare, Arkhianon.
- Game8, список фракций: https://game8.co/games/Chaos-Zero-Nightmare/archives/561426
- Оттуда: что такое фракция, кто в неё входит, какие бывают виды (Xerans, Critias и т.д.).
- Идёт в: лорбук про мир и фракцию персонажа, `tags`.
- Раса и фракция самого персонажа — из раздела 1 или 2, здесь только общее описание.

## 4. История мира — Lore Archive и Story Explained

- Miraheze, архив лора: https://czn.miraheze.org/wiki/Lore_Archive — планеты, события, хронология (например Earth, Speitz, Elvera).
- Game8, сюжет: https://game8.co/games/Chaos-Zero-Nightmare/archives/562656 — есть часть без спойлеров и часть со спойлерами.
- Пересказ без спойлеров: https://chaoszeronightmare.net/story
- Оттуда: что такое Хаос, что случилось с Землёй, кто такие Протосы, что такое SS Nightmare.
- Идёт в: лорбук про мир.

## Что проверено и не подошло

- Fandom по CZN нет: `chaos-zero-nightmare.fandom.com` отдаёт «This wiki does not exist».
- cznmetadecks и prydwen: только статистика и тир-листы, лора нет.
- Фотографии и иконки с игровых сайтов не тянуть: Game8 отдаёт 403. Аватар — только из `tools/avatars_faces.json`.

## Расхождения

- Класс, атрибут, редкость, умения — всегда Game8.
- Био, подарок, сейю — Miraheze или NamuWiki. Пример: Kayron, подарок — Miraheze даёт Hidden Card, Game8 пишет Void (это атрибут). Верным считаем Miraheze.
- Расхождение записывать в отчёт по карточке.

## Отчёт по карточке

Для каждого поля — URL источника. Нет URL — поле не заполнено.

## Ритм работы

Одна карточка за один прогон. Не пачка: при 3–5 карточках за раз модель выдыхается и штампует клише.

Факты о сайтах и инструментах (почему web_search даёт 403, чем открывать) — `docs/WEB-SOURCES.md`.
