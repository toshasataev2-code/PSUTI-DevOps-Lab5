# Лабораторная работа №5 — DevOps

## Индивидуальное задание №30

Разработать интерфейс единого текстового поиска по событиям, артистам, площадкам и сериям мероприятий с раздельным отображением категорий.

Проект **Kazan Events** — frontend на Flask. Сейчас реализована форма ввода запроса и четыре раздела для отображения результатов. Поиск демонстрационный: подключение frontend к API пока не настроено.

## Структура проекта

```text
├── app.py
├── requirements.txt
├── Dockerfile
├── compose.yml
├── templates/
│   └── index.html
└── static/
    └── style.css
```

## Используемые технологии

- Python, Flask, Gunicorn
- Docker, Docker Compose
- PostgreSQL + PostGIS
- Backend: [nelkor/kazan-events](https://github.com/nelkor/kazan-events)

## Запуск

Необходим установленный и запущенный Docker Desktop.

В PowerShell из папки проекта выполнить:

```powershell
docker compose up -d --build
```

Проверить состояние контейнеров:

```powershell
docker compose ps
```

Открыть приложение:

- Frontend: http://localhost:5000
- Backend API: http://localhost:8000/docs

## Полезные команды

```powershell
docker compose logs          # просмотр логов
docker compose down          # остановка контейнеров
docker compose up -d --build # пересборка и запуск
```

## Кратко о выполненной работе

1. Создан интерфейс поиска на Flask с четырьмя отдельными разделами.
2. Добавлены HTML-шаблон и CSS-оформление.
3. Подготовлен Dockerfile для frontend.
4. Создан compose.yml для запуска frontend, backend и базы данных.
5. Проверен запуск контейнеров с помощью Docker Compose.

Backend используется из [репозитория Kazan Events](https://github.com/nelkor/kazan-events).
