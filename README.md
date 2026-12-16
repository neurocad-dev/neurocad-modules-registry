# neurocad-modules-registry

Единый реестр имён модулей **neurocad-dev**. Модуль — папка `app/core/<name>/`
с `module.py` (роутер). Имя модуля глобально уникально: оно же `nc_modules.name`,
префикс URL `/<name>` и имя папки.

## Как занять имя

1. Создайте файл `modules/<name>.json`:
   ```json
   {
     "name": "orders",
     "owner": "aleksmir",
     "version": "0.1.0",
     "description": "Заказы: список, статусы, оформление",
     "source": "https://github.com/aleksmir-dev/neurocad-modules/tree/main/orders",
     "ui_path": "/core/orders",
     "created_at": "2026-12-16"
   }
   ```
2. Откройте Pull Request. GitHub Action проверит формат и уникальность имени
   (файл `modules/<name>.json`, `name` = имя файла, допустимые символы).
3. После мержа имя закреплено за владельцем.

## Правила имён

- глобальные имена — `^[a-z][a-z0-9_]{2,30}$`; выдаются после ревью (PR);
- личные (без ревью) — с префиксом автора: `<author>_<name>` (напр. `alex_orders`);
- занятые имена нельзя переиспользовать (кроме передачи владельца явным PR).

## Встроенные имена

Заняты библиотекой/сайтом, не выдаются: `webapp`, `catalog`, `htmlpage`, `generator`
(см. их файлы в `modules/`).

## Проверка из кода

```bash
neurocad-dev module check orders       # свободно / занято (владелец, версия)
```

Библиотека ходит в GitHub API этого репозитория:
`https://api.github.com/repos/aleksmir-dev/neurocad-modules-registry/contents/modules/<name>.json`.
