# Devman Push Notification Bot🔔

Телеграм-бот, который присылает уведомление, когда преподаватель Devman проверил домашнюю работу.
Использует Long Polling API Devman вместо постоянного опроса сайта.

## Как запустить🚀

1. Клонируйте репозиторий:
   ```
   git clone https://github.com/ваш_username/ваш_репозиторий.git
   cd ваш_репозиторий
   ```

2. Установите зависимости:
   ```
   pip install -r requirements.txt
   ```

3. Создайте файл `.env` в корне проекта:
   ```
   DEVMAN_TOKEN=ваш_токен_devman
   TG_BOT_TOKEN=токен_вашего_телеграм_бота
   TG_CHAT_ID=ваш_telegram_chat_id
   ```

4. Запустите:
   ```
   python notify_bot.py
   ```

## Переменные окружения🗂️

- `DEVMAN_TOKEN` — токен API Devman, получить можно на https://dvmn.org/api/docs/
- `TG_BOT_TOKEN` — токен Telegram-бота, получить у [@BotFather](https://t.me/BotFather)
- `TG_CHAT_ID` — ваш числовой ID в Telegram, узнать можно у [@userinfobot](https://t.me/userinfobot)

## Как это работает🧑‍💻

Бот отправляет запрос к Long Polling API Devman (`https://dvmn.org/api/long_polling/`).
Сервер держит соединение открытым до 90 секунд и отвечает, как только появляется новая проверка работы. Если за это время ничего не произошло — приходит статус `timeout`, и бот повторяет запрос с обновлённым `timestamp`.

Бот устойчив к сетевым сбоям:
- при `ReadTimeout` — просто повторяет запрос;
- при `ConnectionError` (например, при отключении интернета) — ждёт несколько секунд и пробует снова.

## Цель проекта🎯

Учебный проект курса Devman «Python-разработчик с нуля до мидла».
