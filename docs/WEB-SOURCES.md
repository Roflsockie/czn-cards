# Сайты-источники и инструменты: как читать (проверено 14–15.12.2026)

Этот файл — «зарубка»: не удалять и не переписывать. Если агент снова решит, что источник «не существует» — он ошибся с инструментом, а не с источником.

## Главное: web_search и fetch не работают для этих сайтов

Большинство нужных сайтов закрыты от простых запросов. `web_search`, обычный `fetch`/`curl` без браузера, `read_url` без `live` дают HTTP 403 или пустой текст. Это БЛОКИРОВКА, а не отсутствие сайта.

Из этого нельзя делать вывод «источника нет», «вики не существует», «сайт не работает».

Обойти можно ТОЛЬКО настоящим браузером: он грузит страницу как человек — со скриптами, куки и заголовками.

### Чем открывать: Freebuff-агент (облако, ПК)

Скилл `project-cloud-browser`, порядок строго такой:
1. `preview_status` — есть ли вкладка, взять `tabId`.
2. `preview_open` с URL (mode `browser`).
3. `preview_snapshot` — прочитать текст страницы; ссылки и поля получают `uid`.
4. `preview_click`, `preview_type`, `preview_evaluate` — вкладки, фильтры, кнопки.
5. `preview_logs` — если что-то не открылось или ошибка в консоли.
6. `preview_screenshot` — если нужно увидеть глазами.
Если `preview_*` не пробовал — писать «не могу открыть» запрещено. `web_search` — только для поиска нужного URL, не для чтения страницы.

### Чем открывать: OpenCode на телефоне (Android)

Инструмент `tbp` — настоящий Chromium в Xvfb (sкриншот страницы, клики, текст). Скилл `project-cloud-browser` с `preview_*` там недоступен. `web_search` и `fetch` там так же дают 403.

## Список источников (все рабочие, проверены)

1. Miraheze — ОСНОВНОЙ источник лора: https://czn.miraheze.org/wiki/<Имя> (проверено: czn.miraheze.org/wiki/Kayron → 200).
   Что брать: характер, манера речи, бытовые сцены, био, подарок, сейю. Разделы: Town Visits, Counseling, Voice, Game Description.
   Сцены и реплики — на подстраницах `/voice` (JP/KR/EN), `/counseling`, `/town_visits`; на самой странице только ссылки-вкладки.
   Мир и фракции: https://czn.miraheze.org/wiki/Lore_Archive (планеты, фракции: Xera Empire, The Holy Crusaders, Terrascion, Ironrain, Peltion, Sileyma, Wanderer, SS Nightmare, Arkhianon). Страницы фракций лежат по адресу `Lore_Archive/<Фракция>`, например `/wiki/Lore_Archive/Terrascion`.
   Не брать: статы и умения (это Game8). Возраста на страницах нет — `не указан`.
2. Game8 — лучший известный по характеристикам, но НЕПОЛНЫЙ по персонажам: https://game8.co/games/Chaos-Zero-Nightmare/archives/...
   Список персонажей: https://game8.co/games/Chaos-Zero-Nightmare/archives/560158 (женские) и /558105 (все).
   Фракции: https://game8.co/games/Chaos-Zero-Nightmare/archives/561426
   Сюжет: https://game8.co/games/Chaos-Zero-Nightmare/archives/562656
   Что брать: класс, атрибут, редкость, статы, названия и эффекты карт, Potential, Manifest Ego, сейю (JP/KR).
   Не брать: характер и реплики. Часть лора персонажей там отсутствует — добирать с других источников. Подарок на Game8 ненадёжен: там название карты.
   Картинки и иконки с Game8 не тянуть: 403.
3. TV Tropes — запасной по характеру: https://tvtropes.org/pmwiki/pmwiki.php/Characters/ChaosZeroNightmare (только если у персонажа есть своя папка; у Kayron и Haru есть, проверено 15.12.2026).
4. NamuWiki (корейский оригинал) — био, фракция, раса, день рождения, подарки, сейю. При расхождении верить Miraheze/NamuWiki, а не Game8 (пример: подарок Kayron — Miraheze: Hidden Card, Game8: Void).
5. Японская вики https://nightmare.aosns.com/ — запасной по умениям. В headless-браузере Cloudflare показывает «Just a moment…»; это блокировка, а не отсутствие сайта.
6. https://chaoszeronightmare.net/ — неофициальный фан-сайт (сам пишет «Unofficial fan site»), не источник.

## Что точно НЕ источник

- Официальный сайт игры (`https://chaoszeronightmare.onstove.com`) — НЕЛЬЗЯ брать: там неправильные данные о персонажах (виды и др.), расхождения с остальными источниками. Только для понимания смысла, не для фактов карточек.
- Fandom по CZN не существует: chaos-zero-nightmare.fandom.com → «This wiki does not exist».
- cznmetadecks, prydwen, czn.gg, gamevika — только статы и тир-листы, лора нет.

## Если непонятно, какой источник прав

1. Сначала открыть браузером профильные сайты из `docs/SOURCES.md` и сравнить.
2. Если всё равно непонятно — прошерстить рейтинги, гайды и отзывы игроков: где про лор этого персонажа описано полнее всего (не только статы и классы).
3. Выбранный список источников записать в `docs/SOURCES.md`, только потом писать карточку.
4. Каждый факт в карточке — с URL и короткой цитатой оттуда.

## Почему это здесь

AGENTS.md раньше писал «Miraheze и Fandom не существуют» — это ошибка агента, который получил 403 через web_search и поверил. Miraheze существует и является основным источником. Правило: результат 403 = проблема инструмента, а не источник.

## Проверка браузером 15.12.2026: подробный лог (Kayron, Haru)

Инструмент — `tbp` (Chromium 0.1.0a1 на Xvfb), не `curl` и не `web_search`.

| Что | Как проверяли |
|---|---|
| Miraheze | `tbp goto https://czn.miraheze.org/wiki/<Имя>` + `tbp text` |
| Game8 | `tbp goto https://game8.co/games/Chaos-Zero-Nightmare/archives/<id>` + `tbp text` |
| TV Tropes | `tbp goto …/Characters/ChaosZeroNightmare`, папки персонажей в DOM |
| NamuWiki | `tbp goto` на статью `카오스 제로 나이트메어` |
| Официальный сайт | `tbp goto https://chaoszeronightmare.onstove.com/ko` |

### 1. Лор, голос, био, подарок, ДР, сейю — Miraheze

Страница Kayron: `https://czn.miraheze.org/wiki/Kayron`, заголовок «Kayron - Chaos Zero Nightmare».

Есть: Game Description, Promotion, Stats (HP 85 / ATK 150 / DEF 50), Ego Manifestation, Affinity, Gifts, редкость SSR, атрибут Purple, класс Psionic, пол Male, вид Human, день рождения 31 декабря, подарок Hidden Card, фракция Wanderer, сейю JP Shinichiro Miki / KR Jaeheon Jeong / CN Chen Runqiu.

Нет на самой странице: реплик, сцен, названий карт. Они на подстраницах `/wiki/Kayron/voice` (реплики JP/KR/EN: «艦長。», «함장.», «Captain.»), `/wiki/Kayron/counseling`, `/wiki/Kayron/town_visits`.

Haru: `https://czn.miraheze.org/wiki/Haru`, заголовок «Haru - Chaos Zero Nightmare». Есть: SSR, Blue, Striker, Female, Human, 30 мая, подарок Legendary Combat Manual, Terrascion, сейю JP Hina Youmiya / KR Ian Kim / CN Mi Hu.

Возраст: поля Age нет ни у Kayron, ни у Haru — писать `не указан`.

### 2. Статы, умения, класс, атрибут, редкость — Game8

Kayron: `https://game8.co/games/Chaos-Zero-Nightmare/archives/560113`, заголовок «Kayron Character Cards and Potential Materials».

Есть: Type Psionic, Faction Wanderer, Rarity 5★, Attribute Void, Attack 150 / Defense 50 / Health 85 / Crit 3% / Crit Damage 125%, карты, Potential, Manifest Ego, Gender, Race, Birthday, Gift, сейю JP/KR.

Нет: реплик, сцен, counseling, сейю CN и характера — Game8 не источник лора.

Haru: `https://game8.co/games/Chaos-Zero-Nightmare/archives/560074`, заголовок «Haru Character Cards and Potential Materials». Есть: Striker, Terrascion, 5★, Justice, статы 160/45/90, карты, Potential, Ego, JP/KR.

Списки: `archives/560158` — «All Female Characters» (Kayron там нет, он мужчина), `archives/558105` — все персонажи; id находится по ссылке на странице списка.

### 3. Виды, фракции, категории

Miraheze Lore Archive: `https://czn.miraheze.org/wiki/Lore_Archive`, заголовок «Lore Archive - Chaos Zero Nightmare». Разделы: World, Background (Earth, Speitz, Elvera, Ark Trion и др.), Faction (Xera Empire, The Holy Crusaders, Terrascion, Ironrain, Peltion, Sileyma, Wanderer, SS Nightmare, Arkhianon), Science, Terminology.

Фракции: `Lore_Archive/<Фракция>` работает (`/wiki/Lore_Archive/Terrascion`), а `/wiki/Terrascion` — «There is currently no text in this page».

Game8: `archives/561426`, заголовок «List of All Factions». 7 фракций и состав. Видов (Xerans, Critias) там нет.

### 4. История мира

Miraheze: `https://czn.miraheze.org/wiki/Lore_Archive/Earth`, заголовок «Lore Archive/Earth». Земля — родина человечества, Хаос вынудил уйти за 36 часов, зона Chaos Alpha под совместным управлением фракций.

Game8: `archives/562656`, заголовок «Story Explained». Две части: без спойлеров и со спойлерами.

### Расхождения на живых страницах

- Kayron, подарок: Miraheze Hidden Card, Game8 Void (Void — атрибут).
- Haru, подарок: Miraheze Legendary Combat Manual, Game8 Mass Charge (Mass Charge — карта).
- Атрибут: Miraheze цвет (Purple, Blue), Game8 имя (Void, Justice).
- Сейю: Miraheze JP/KR/CN, Game8 JP/KR.
- TV Tropes: папки Haru и Kayron содержат Combatant Type, Element, Voiced by. При повторной загрузке сайт показал заглушку про адблок — контент есть, но headless иногда не отдаёт.

### Что не открылось и почему это не «сайта нет»

- `nightmare.aosns.com` — Cloudflare, заголовок «Just a moment...», «Performing security verification». Нужен обычный браузер с куками.
- `chaoszeronightmare.com` — DNS NXDOMAIN, домен не существует.
- `chaoszeronightmare.net` — открылся, но это неофициальный фан-сайт, не источник.
- Официальный сайт `chaoszeronightmare.onstove.com` открылся, но данные персонажей там неверные — не источник.

### Итог: поле → сайт

| Поле | Сайт |
|---|---|
| Характер, сцены, реплики, манера речи | Miraheze (`/voice`, `/counseling`, `/town_visits`) |
| Game Description, био | Miraheze (официальный текст), Game8 — тот же текст |
| Фракция, вид, день рождения, подарок, сейю | Miraheze |
| Класс, атрибут, редкость, статы, карты, Potential, Ego | Game8 |
| Фракции и мир | Miraheze Lore Archive, Game8 — список фракций и Story Explained |
| Тропы и отношение к Капитану | TV Tropes (папка персонажа), если есть |
| Резерв | NamuWiki, японская вики (через обычный браузер) |
