# Лабораторная работа №5 — DevOps

## Индивидуальное задание №30

**Тема:** разработать интерфейс единого текстового поиска по событиям, артистам, площадкам и сериям мероприятий с раздельным отображением найденных сущностей.

Проект — frontend-приложение **Kazan Events** на Flask. Интерфейс содержит одно поле ввода и четыре самостоятельных раздела результатов: «События», «Артисты», «Площадки» и «Серии мероприятий».

> **Текущий статус поиска:** реализована HTML-форма GET с параметром `q` и отображение введённого запроса. Реальный поиск по данным и подключение frontend к API пока не реализованы; разделы результатов являются демонстрационными заглушками.

## 1. Структура проекта

```text
kazan-events-frontend/
├── app.py                 # Flask-приложение и маршрут главной страницы
├── requirements.txt       # Python-зависимости
├── Dockerfile             # Сборка образа frontend
├── compose.yml            # Запуск базы данных, backend и frontend
├── README.md              # Описание проекта и инструкция
├── templates/
│   └── index.html         # HTML-шаблон страницы поиска
└── static/
    └── style.css          # Стили и адаптивная вёрстка
```

## 2. Используемые технологии

- **Python 3.12** и **Flask** — серверная часть frontend, рендеринг HTML-шаблона.
- **Gunicorn** — WSGI-сервер для запуска Flask-приложения в контейнере.
- **Docker** и **Docker Compose** — сборка и совместный запуск сервисов.
- **PostgreSQL + PostGIS** — база данных backend.
- **Kazan Events backend** — готовый backend из репозитория [nelkor/kazan-events](https://github.com/nelkor/kazan-events).

## 3. Архитектура Docker Compose

Файл `compose.yml` описывает три сервиса:

| Сервис | Назначение | Порт на компьютере |
|---|---|---|
| `db` | PostgreSQL с PostGIS, хранение данных backend | внутренний порт 5432 |
| `backend` | Готовый API-сервер Kazan Events | 8000 |
| `frontend` | Flask-интерфейс поиска, собирается из локального Dockerfile | 5000 |

Backend подключается к базе данных по имени сервиса `db`. Он запускается после того, как проверка готовности базы данных пройдёт успешно. Frontend запускается после успешной проверки готовности backend.

Для backend используются демонстрационные данные (`SEED_MODE=sample`). Данные PostgreSQL сохраняются в Docker volume `db_data`, поэтому они не пропадают при обычной остановке контейнеров.

## 4. Требования перед запуском

Установите:
1. **Docker Desktop** для Windows и дождитесь запуска Docker Engine.
2. **Git** — если планируется клонировать репозиторий или отправлять изменения на GitHub.

Проверить установку можно командами:

```powershell
docker --version
docker compose version
git --version
```

## 5. Запуск проекта

Откройте PowerShell и перейдите в каталог проекта:

```powershell
cd путь\к\kazan-events-frontend
```

Запустите все сервисы:

```powershell
docker compose up -d
```

Compose соберёт frontend-образ по `Dockerfile`, загрузит необходимые образы базы данных и backend, затем запустит контейнеры в правильном порядке. При первом запуске загрузка образов может занять несколько минут.

Чтобы посмотреть состояние контейнеров:

```powershell
docker compose ps
```

Сервисы `db` и `backend` должны перейти в состояние `healthy`; frontend должен отображаться как работающий (`Up`).

## 6. Открытие приложения

После успешного запуска откройте в браузере:

- **Frontend:** [http://localhost:5000](http://localhost:5000)
- **Backend API / Swagger UI:** [http://localhost:8000/docs](http://localhost:8000/docs)

На странице frontend находится форма поиска. После отправки формы введённая строка отображается как поисковый запрос, а ниже раздельно представлены четыре категории сущностей.

## 7. Полезные команды Docker

Посмотреть логи всех сервисов:

```powershell
docker compose logs
```

Посмотреть логи конкретного сервиса:

```powershell
docker compose logs frontend
docker compose logs backend
docker compose logs db
```

Пересобрать frontend и перезапустить сервисы после изменения кода:

```powershell
docker compose up -d --build
```

Остановить контейнеры, сохранив данные в volume:

```powershell
docker compose down
```

Остановить контейнеры и удалить volume базы данных (данные БД будут удалены):

```powershell
docker compose down -v
```

## 8. Краткое описание выполненных шагов

1. Создан GitHub fork учебного репозитория и подготовлена рабочая папка проекта.
2. Разработан Flask frontend с HTML-шаблоном страницы Kazan Events и отдельными секциями для четырёх типов сущностей.
3. Добавлены CSS-стили и адаптация страницы для небольших экранов.
4. Подготовлен `requirements.txt` с зависимостями Flask и Gunicorn.
5. Создан `Dockerfile` для сборки контейнера frontend на основе `python:3.12-slim`.
6. Создан `compose.yml` с сервисами PostgreSQL/PostGIS, готовым backend Kazan Events и frontend.
7. Добавлены проверки готовности базы данных и backend, а также постоянный volume для данных PostgreSQL.
8. Проверена конфигурация Compose и выполнен запуск командой `docker compose up -d --build`.
9. Проверено состояние контейнеров командой `docker compose ps`: база данных и backend запущены и прошли healthcheck, frontend работает.
10. Подготовлен README с описанием архитектуры, запуском и полезными командами.

## 9. Учебные материалы и условия задания

- [Исходный backend Kazan Events](https://github.com/nelkor/kazan-events)
- [Мой fork лабораторной работы](https://github.com/toshasataev2-code/PSUTI-DevOps-Lab5)

По условиям лабораторной результат должен запускаться командой `docker compose up -d`. В рамках задания разрабатываются frontend и `compose.yml`, а backend используется из указанного репозитория.
