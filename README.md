# CZN Cards

Карточки персонажей **Chaos Zero Nightmare** в формате `urv-char` v2 (JSON).
Собраны по лору игры. В этих карточках `{{user}}` — **Капитан**.

## Ссылки

- **Каталог (живая страница):** https://roflsockie.github.io/czn-cards/ — обложки, роли, поиск и фильтр по фракции.
- **Исходник каталога:** [index.html](index.html) — новый персонаж добавляется одним объектом в массив `CZN_CARDS`.
- **Кит и промт для сборки:** [Roflsockie/urv-char-kit](https://github.com/Roflsockie/urv-char-kit) — `urv-ai-prompt.md`, `FORMAT-REPLIK.md`, шпаргалка по каомодзи, база каомодзи, шаблон `TEMPLATE-urv-char-v2.json`.
- **Перенос карточки по частям:** [copy.html](copy.html) — выбираешь JSON, страница режет его на части и копирует по одной, если чат не принимает файл целиком.
- **Заметки и правила сборки:** [NOTES.md](NOTES.md) — что читать перед новой карточкой.

## Карточки

| Персонаж | Файл | Ссылка для импорта |
|---|---|---|
| Хару | [cards/Haru_Profile.json](cards/Haru_Profile.json) | https://raw.githubusercontent.com/Roflsockie/czn-cards/main/cards/Haru_Profile.json |
| Блейзбелл | [cards/Blazebell_Profile.json](cards/Blazebell_Profile.json) | https://raw.githubusercontent.com/Roflsockie/czn-cards/main/cards/Blazebell_Profile.json |
| Рита | [cards/Rita_Profile.json](cards/Rita_Profile.json) | https://raw.githubusercontent.com/Roflsockie/czn-cards/main/cards/Rita_Profile.json |
| Мэй Линь | [cards/Mei_Lin_Profile.json](cards/Mei_Lin_Profile.json) | https://raw.githubusercontent.com/Roflsockie/czn-cards/main/cards/Mei_Lin_Profile.json |
| Халипе | [cards/Khalipe_Profile.json](cards/Khalipe_Profile.json) | https://raw.githubusercontent.com/Roflsockie/czn-cards/main/cards/Khalipe_Profile.json |

## Как импортировать

1. Открой прямую ссылку на файл (raw) или скачай `.json`.
2. Импортируй в приложение — тип `urv-char`, версия `2`.
3. Аватар тянется по ссылке в поле `avatar`, отдельно грузить не нужно.

## Структура

```
czn-cards/
  index.html          — каталог для GitHub Pages
  copy.html           — перенос карточки по частям
  NOTES.md            — лор, правила сборки, формат речи
  README.md           — эта страница
  cards/              — сами карточки (.json)
```

## Что внутри карточки

```json
{
  "type": "urv-char",
  "version": 2,
  "data": {
    "name": "...",
    "avatar": "...",
    "description": "...",
    "systemPrompt": "...",
    "firstMessage": [ "...", "..." ],
    "reminderMessage": "...",
    "lorebook": { }
  }
}
```

- `description` — короткое описание персонажа.
- `systemPrompt` — характер, речь, поведение. Без правил формата.
- `firstMessage` — 5 приветствий.
- `reminderMessage` — одна строка формата речи (единственное место, где он живёт).
- `lorebook` — лор отдельными записями с ключами.

## Формат речи

Живёт **только в `reminderMessage`**:

> Формат: *действия* курсивом, речь — через тире «...». Мысль — всегда одной строкой: ```он смотрит, пусть смотрит``` — бэктики вплотную к тексту, переносов внутри нет. Каомодзи — на новой строке.

Продублировать его в `systemPrompt` нельзя: правила задвоятся, и модель начнёт путаться. Поэтому карточки этого репозитория **не нужно прогонять через программу** — формат уже стоит при сборке.

## Правила

- `{{user}}` = **Капитан**, и только в этом репозитории.
- Лор только по игре, в книгу знаний, без домыслов.
- Не чистить поля с уникальным текстом и не добавлять пустые заглушки.
- Подробнее — [NOTES.md](NOTES.md).

## Как собрать карточку

1. Прочитай `NOTES.md`.
2. Возьми ссылку на аватар только из `tools/avatars_faces.json` (по имени персонажа).
3. Собери карточку по шаблону `urv-char` v2.
4. Запусти `python3 tools/check_cards.py` и убедись, что он завершается с кодом 0.
   - Лорбука: не менее 3 записей, больше — допустимо.
   - Провал проверки никогда не исправляется удалением текста карточки: исправь проверку или структуру, а уникальный текст не трогай без согласия владельца.
5. Обнови `docs/characters.md` и `index.html`.
6. Закоммить изменения.
