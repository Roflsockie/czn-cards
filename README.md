# CZN Cards

Карточки персонажей **Chaos Zero Nightmare** в формате `urv-char` v2 (JSON).
Собраны по лору игры. В этих карточках `{{user}}` — **Капитан**.

## Ссылки

- **Каталог (живая страница):** https://roflsockie.github.io/czn-cards/ — обложки, роли, поиск и фильтр по фракции.
- **Исходник каталога:** [index.html](index.html).
- **Перенос карточки по частям:** [copy.html](copy.html).
- **Главная документация по сборке карточки:** [docs/SBORKA-KARTY.md](docs/SBORKA-KARTY.md).
- **Правила для агента:** [AGENTS.md](AGENTS.md).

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
  docs/SBORKA-KARTY.md — главный документ по сборке карточки
  docs/characters.md   — список персонажей и их поля
  cards/               — сами карточки (.json)
  tools/               — скрипты проверки и сборки
  index.html           — каталог для GitHub Pages
  copy.html            — перенос карточки по частям
  AGENTS.md            — правила для агента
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
    "firstMessage": [ "..." ],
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

## Правила

- `{{user}}` = **Капитан**, и только в этом репозитории.
- Лор только по игре, в книгу знаний, без домыслов.
- Не чистить поля с уникальным текстом и не добавлять пустые заглушки.
