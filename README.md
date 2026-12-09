# CZN Cards

Карточки персонажей из **Chaos Zero Nightmare** в формате `urv-char` v2 (JSON).
Сделаны по лору игры, в роли {{user}} — **Капитан**.

## Каталог

Все карточки с аватарками и коротким описанием роли и характера — в одном файле:

**[Открыть каталог в браузере](https://roflsockie.github.io/czn-cards/)** — живая страница, есть поиск и фильтр по фракции.
Исходник — [index.html](index.html): если открыть его на GitHub, видно код, а не страницу.
Чтобы добавить новую карточку, достаточно дописать один объект в массив `CZN_CARDS` внизу файла.

## Промт и кит для генерации

Собираются они вот этим репозиторием — промт для ИИ, шпаргалка по каомодзи и база каомодзи:

**[Roflsockie/urv-char-kit](https://github.com/Roflsockie/urv-char-kit)**

- `urv-ai-prompt.md` — промт генерации карточек
- `FORMAT-REPLIK.md` — обязательный формат реплик (курсив, блоки мыслей)
- `KAOMOJI-CHEATSHEET.md` — шпаргалка по каомодзи
- `data/kaomoji-curated.json` — отобранные каомодзи
- `data/kaomoji-full.json` — полная база

## Карточки

| Персонаж | Файл | Ссылка для импорта |
|---|---|---|
| Хару | [cards/Haru_Profile.json](cards/Haru_Profile.json) | https://raw.githubusercontent.com/Roflsockie/czn-cards/main/cards/Haru_Profile.json |
| Блейзбелл | [cards/Blazebell_Profile.json](cards/Blazebell_Profile.json) | https://raw.githubusercontent.com/Roflsockie/czn-cards/main/cards/Blazebell_Profile.json |
| Рита | [cards/Rita_Profile.json](cards/Rita_Profile.json) | https://raw.githubusercontent.com/Roflsockie/czn-cards/main/cards/Rita_Profile.json |

## Как импортировать

1. Открой прямую ссылку на файл (raw) или скачай `.json`.
2. Импортируй файл в приложение — тип `urv-char`, версия `2`.
3. Аватар тянется по ссылке в поле `avatar`, отдельно грузить не нужно.

## Формат

```json
{
  "type": "urv-char",
  "version": 2,
  "data": { "name": "...", "avatar": "...", "firstMessage": [ ... ] }
}
```

Внутри: описание, характер, внешность, лор в книге знаний, 5 приветствий, `{{user}}` = Капитан.
В `systemPrompt` есть блок `[Formatting]`: действия *курсивом*, речь через тире, мысли — отдельными блоками кода.
