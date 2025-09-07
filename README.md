## TeleBot3 — Telegram бот с математическими викторинами для групп

Лёгкий Telegram‑бот на aiogram, который периодически отправляет в группы математические примеры. Участники соревнуются, кто быстрее даст правильный ответ. Есть настройки частоты, типов примеров, автоудаления сообщений, локальная и глобальная статистика.

### Возможности
- **Математическая игра в группах**: автогенерация примеров по достижении N сообщений
- **Типы примеров**: `+`, `-`, `*`, `/`, корень `√`, кубический корень `∛`, логарифм `log`
- **Настройки чата**: включение/выключение игры, число сообщений до примера, включение/исключение типов, автоудаление ответов и команд
- **Статистика**: личная, локальный топ чата, глобальный топ
- **Админ‑утилиты**: мягкая остановка игры с ожиданием завершения текущих примеров
- **Локализация**: RU/EN заготовки в `langs/`

### Стек
- Python 3.10+
- [aiogram v3](https://docs.aiogram.dev/) (бот и роутеры)
- `aiomysql` (MySQL/MariaDB пул соединений)

### Структура проекта (основное)
- `main.py` — входная точка, запуск пула и диспетчера
- `create_bot.py` — инициализация `Bot` и `Dispatcher`
- `handlers/` — роутеры:
  - `commands_chat.py` — команды для супергрупп: `/math`, `/mathme`, `/mathtop`, `/settings`, `/cancel`
  - `commands_ls.py` — личные сообщения: `/start`, админ: `/stats`, `/irisstop`
  - `math_game.py` — логика игры и генерации примеров
  - `inline.py` — обработчики инлайн‑кнопок настроек
- `dbmanager.py` — подключения, модели/методы БД, расчёты статистики
- `middlewares/` — промежуточные слои (бан‑чек)
- `langs/` — языковые строки
- `gui.py`, `callbackdata.py` — клавиатуры и callback‑данные
- `config.py` — конфигурация (см. безопасность ниже)

### Быстрый старт
1) Установите зависимости
```bash
python -m venv .venv && .venv\Scripts\activate
pip install -U pip
pip install aiogram aiomysql python-dotenv
```

2) Создайте файл `.env` рядом с `main.py` и заполните переменные
```env
BOT_TOKEN=123456:telegram-bot-token
DB_HOST=127.0.0.1
DB_USER=user
DB_PASSWORD=password
DB_NAME=iris_tg
ADMIN_IDS=1111111
```

`config.py` читает значения из переменных окружения (через `python-dotenv`).

3) Подготовьте БД (MySQL/MariaDB)
Создайте таблицы, соответствующие используемым полям в коде:
```sql
-- Таблица чатов
CREATE TABLE IF NOT EXISTS chats (
  chat_id BIGINT PRIMARY KEY,
  mathon TINYINT NOT NULL DEFAULT 1,
  max_messages INT NOT NULL DEFAULT 50,
  mathdisable JSON NOT NULL DEFAULT (JSON_OBJECT('disable', JSON_ARRAY())),
  autodelete_on TINYINT NOT NULL DEFAULT 0,
  autodelete_minutes INT NOT NULL DEFAULT 5
);

-- Решённые примеры
CREATE TABLE IF NOT EXISTS maths (
  id BIGINT AUTO_INCREMENT PRIMARY KEY,
  user_id BIGINT NOT NULL,
  chat_id BIGINT NOT NULL,
  math VARCHAR(255) NOT NULL,
  answer VARCHAR(64) NOT NULL,
  solution_time INT NOT NULL,
  times TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Пользователи (для бана)
CREATE TABLE IF NOT EXISTS user (
  user_id BIGINT PRIMARY KEY,
  isban TINYINT NOT NULL DEFAULT 0
);
```

4) Запуск
```bash
python main.py
```

По умолчанию лог пишется в `app.log`.

### Команды
- В личных сообщениях:
  - `/start` — описание и меню
  - Админ: `/stats`, `/irisstop` (ожидание завершения активных примеров и остановка)

- В чатах:
  - `/math` — состояние игры по чату (сколько сообщений до примера или если висит нерешённый)
  - `/mathme` — ваша статистика
  - `/mathtop` — топ 5 пользователей в чате
  - `/settings` — настройки чата (только админы чата)
  - `/cancel` — отмена действий в настройках

Настройки доступны через инлайн‑кнопки: включение/выключение игры, изменение `max_messages`, настройка типов примеров, автоудаление (`on/off` и интервал в минутах).

### Переменные и параметры игры
- `max_messages` — число сообщений между примерами (20–1000)
- `mathdisable.disable` — массив выключенных типов примеров
- `autodelete_on`, `autodelete_minutes` — автоудаление команд/ответов

### Локализация
Строки находятся в `langs/ru.py`, `langs/en.py`. Загрузка через `langs_manager.load()`.

