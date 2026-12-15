# Источники данных для карточек CZN

Правило: один вопрос — один сайт. Не читать всё подряд: открывать только тот раздел, который нужен для поля.

## 1. Лор персонажа, голос, био, подарок, ДР, сейю — Miraheze, страница персонажа

- Адрес: https://czn.miraheze.org/wiki/<Имя>, например `https://czn.miraheze.org/wiki/Kayron` (проверено браузером 15.12.2026, заголовок «Kayron - Chaos Zero Nightmare»).
- Сцены и реплики лежат на подстраницах, каждая открывается отдельно: `/voice` — реплики на JP/KR/EN, `/counseling`, `/town_visits`. На самой странице их нет, только ссылки-вкладки.
- Есть на странице: Game Description (официальный текст), Promotion, Stats (HP/ATK/DEF), Ego Manifestation, Affinity, Gifts, а также редкость, атрибут, класс, пол, вид, день рождения, подарок, фракция, сейю JP/KR/CN.
- Нет: названий карт и умений (только Ego), возраста.
- Запасной по характеру и тропам: TV Tropes `https://tvtropes.org/pmwiki/pmwiki.php/Characters/ChaosZeroNightmare`. У Kayron и Haru там есть свои папки — проверено 15.12.2026.
- Идёт в: `description`, `firstMessage`, `systemPrompt`, лорбук про характер.
- Не брать отсюда: статы, названия карт и умения (это раздел 2).

## 2. Статы, умения, класс, атрибут, редкость — Game8, страница персонажа

- Списки: https://game8.co/games/Chaos-Zero-Nightmare/archives/560158 (женские персонажи, проверено: заголовок «All Female Characters») и https://game8.co/games/Chaos-Zero-Nightmare/archives/558105 (все).
- Страница: `https://game8.co/games/Chaos-Zero-Nightmare/archives/<id>`, например Kayron `/560113`, Haru `/560074`. Id ищется на странице списка, а не угадывается.
- Есть: класс (Type), фракция, редкость, атрибут, Attack/Defense/Health/Crit Chance/Crit Damage, карты и их эффекты, Potential, Manifest Ego, подарок, сейю JP/KR.
- Нет: реплик, сцен, counseling, сейю CN, характера. Лор и голос здесь не брать.
- Подарок на Game8 ненадёжен: там стоит название карты (Kayron — Void, Haru — Mass Charge). Подарок брать только с Miraheze.
- Атрибут: Game8 пишет игровое имя (Void, Justice), Miraheze — цвет (Purple, Blue). В карточку — имя с Game8.
- Запасной по умениям: японская вики https://nightmare.aosns.com/ (в headless-браузере Cloudflare показывает «Just a moment…»; это блокировка, а не отсутствие сайта).

## 3. Виды, фракции, категории — Lore Archive и список фракций

- Miraheze, архив лора: https://czn.miraheze.org/wiki/Lore_Archive. Фракции лежат по адресу `Lore_Archive/<Фракция>`, например `https://czn.miraheze.org/wiki/Lore_Archive/Terrascion`; адрес `/wiki/Terrascion` — пустая страница (проверено 15.12.2026).
- Страницы фракций: Xera Empire, The Holy Crusaders, Terrascion, Ironrain, Peltion, Sileyma, Wanderer, SS Nightmare, Arkhianon.
- Game8, список фракций: https://game8.co/games/Chaos-Zero-Nightmare/archives/561426 — 7 играбельных фракций и кто в них входит. Видов (Xerans, Critias) там нет.
- Оттуда: что такое фракция и кто в неё входит. Раса и фракция самого персонажа — с его страницы (раздел 1 или 2).
- Идёт в: лорбук про мир и фракцию персонажа, `tags`.

## 4. История мира — Lore Archive и Story Explained

- Miraheze, архив лора: https://czn.miraheze.org/wiki/Lore_Archive — планеты и события по адресам `Lore_Archive/Earth`, `Lore_Archive/Speitz`, `Lore_Archive/Elvera` и т.д. (страница Earth проверена 15.12.2026).
- Game8, сюжет: https://game8.co/games/Chaos-Zero-Nightmare/archives/562656 — Story Explained, есть часть без спойлеров и часть со спойлерами (проверено).
- chaoszeronightmare.net — неофициальный фан-сайт (сам это пишет), не источник.
- Официальный сайт игры `https://chaoszeronightmare.onstove.com` — не источник: данные персонажей там неверные (правило Ogi).
- Оттуда: что такое Хаос, что случилось с Землёй, кто такие Протосы, что такое SS Nightmare.
- Идёт в: лорбук про мир.

## Что проверено и не подошло

- Fandom по CZN нет: `chaos-zero-nightmare.fandom.com` отдаёт «This wiki does not exist».
- cznmetadecks, prydwen, czn.gg, gamevika: только статистика и тир-листы, лора нет.
- Официальный сайт игры — не источник (правило Ogi).
- Японская вики `nightmare.aosns.com`: в headless-браузере Cloudflare показывает «Just a moment…». Это блокировка, а не «сайта нет»; открывать человеком в обычном браузере.
- Фотографии и иконки с игровых сайтов не тянуть: Game8 отдаёт 403. Аватар — только из `tools/avatars_faces.json`.

## Расхождения (проверено 15.12.2026)

- Kayron, подарок: Miraheze «Hidden Card», Game8 «Void» (это атрибут). Верно — Miraheze.
- Haru, подарок: Miraheze «Legendary Combat Manual», Game8 «Mass Charge» (это карта). Верно — Miraheze.
- Атрибут: Miraheze пишет цвет (Purple, Blue), Game8 — игровое имя (Void, Justice). В карточку — имя с Game8.
- Сейю: Miraheze даёт JP/KR/CN, Game8 — только JP/KR. CN-сейю — только с Miraheze.
- Класс, атрибут, редкость, умения — всегда Game8.
- Расхождение записывать в отчёт по карточке.

## Правила проверки источников

- Сначала браузер, потом вывод. Страницу открывать `tbp` или скиллом `project-cloud-browser`; `read_url` — только если браузера нет.
- `web_search`, `curl` и `fetch` — не доказательство. 403, 406 и «Just a moment» значат «заблокировано», а не «сайта нет».
- Сайт не открылся — повторить (новая вкладка, повторный `goto`, пауза) и только потом писать «не открывается», с URL, заголовком и кодом.
- Зеркало — не источник: факт с копии (czn.gg, cznmetadecks, фан-сайт) подтверждается оригиналом (Miraheze или Game8). Нет подтверждения — поле `не указан`.
- Один вопрос — один сайт: лор — Miraheze, статы — Game8, фракции — Lore Archive. Смешивать сайты в одном поле нельзя.

## Отчёт по карточке

Для каждого поля — URL источника. Нет URL — поле не заполнено.

## Ритм работы

Одна карточка за один прогон. Не пачка: при 3–5 карточках за раз модель выдыхается и штампует клише.

Факты о сайтах и инструментах (почему web_search даёт 403, чем открывать) — `docs/WEB-SOURCES.md`.
