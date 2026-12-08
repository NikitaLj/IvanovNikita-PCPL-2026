import os

import telebot

from handlers import register_handlers


def main():
    token = os.getenv("BOT_TOKEN")
    if not token:
        print("Не найден BOT_TOKEN. Задай токен: export BOT_TOKEN=\"твой_токен\"")
        return
    bot = telebot.TeleBot(token)
    register_handlers(bot)
    print("Бот запущен. Открой его в Telegram и отправь /start.")
    bot.infinity_polling(skip_pending=True)


if __name__ == "__main__":
    main()
