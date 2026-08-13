import os
import time
import logging

import requests
import telegram
from dotenv import load_dotenv

logger = logging.getLogger("devman_bot")


class TelegramLogsHandler(logging.Handler):
    def __init__(self, tg_bot, chat_id):
        super().__init__()
        self.tg_bot = tg_bot
        self.chat_id = chat_id

    def emit(self, record):
        log_entry = self.format(record)
        self.tg_bot.send_message(chat_id=self.chat_id, text=log_entry)


def send_review_notification(bot, chat_id, attempt):
    lesson_title = attempt["lesson_title"]
    lesson_url = attempt.get("lesson_url", "")
    is_negative = attempt["is_negative"]

    if is_negative:
        text = (
            f"У вас проверили работу «{lesson_title}»\n\n"
            f"К сожалению, в работе нашлись ошибки.\n{lesson_url}"
        )
    else:
        text = (
            f"У вас проверили работу «{lesson_title}»\n\n"
            f"Преподавателю всё понравилось, можно приступать к следующему уроку!"
        )

    bot.send_message(chat_id=chat_id, text=text)


def main():
    load_dotenv()
    devman_token = os.environ["DEVMAN_TOKEN"]
    tg_token = os.environ["TG_BOT_TOKEN"]
    chat_id = os.environ["TG_CHAT_ID"]

    logging.basicConfig(level=logging.INFO)

    bot = telegram.Bot(token=tg_token)
    logger.info("Бот запущен")
    logger.addHandler(TelegramLogsHandler(bot, chat_id))
    headers = {"Authorization": f"Token {devman_token}"}
    url = "https://dvmn.org/api/long_polling/"
    timestamp = None

    while True:
        params = {}
        if timestamp:
            params["timestamp"] = timestamp

        try:
            response = requests.get(url, headers=headers, params=params, timeout=90)
            response.raise_for_status()
            review_data = response.json()

            if review_data["status"] == "timeout":
                timestamp = review_data["timestamp_to_request"]
                continue

            elif review_data["status"] == "found":
                timestamp = review_data["last_attempt_timestamp"]
                for attempt in review_data["new_attempts"]:
                    send_review_notification(bot, chat_id, attempt)

        except requests.exceptions.ReadTimeout:
            continue
        except (requests.exceptions.ConnectionError, requests.exceptions.Timeout):
            logger.warning("Connection error, sleeping before retry...")
            time.sleep(10)
            continue
        except Exception:
            logger.exception("Бот упал с ошибкой:")
            time.sleep(10)

if __name__ == "__main__":
    main()
