import random

from telebot import types

from questions import QUESTIONS

sessions = {}


def get_session(chat_id):
    return sessions.setdefault(chat_id, {"score": 0, "total": 0})


def main_menu():
    """Обычные кнопки под полем ввода."""
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add("Новый вопрос", "Мой счёт")
    return keyboard


def answers_keyboard(q_index):
    """Inline-кнопки с вариантами ответа к вопросу."""
    keyboard = types.InlineKeyboardMarkup(row_width=2)
    buttons = [
        types.InlineKeyboardButton(option, callback_data="ans:%d:%d" % (q_index, i))
        for i, option in enumerate(QUESTIONS[q_index]["options"])
    ]
    keyboard.add(*buttons)
    return keyboard


def register_handlers(bot):
    @bot.message_handler(commands=["start", "help"])
    def start(message):
        bot.send_message(
            message.chat.id,
            "Привет! Я бот-викторина по Python.\n"
            "Нажми «Новый вопрос» и выбери ответ кнопкой. "
            "«Мой счёт» покажет результат.",
            reply_markup=main_menu(),
        )

    @bot.message_handler(commands=["quiz"])
    @bot.message_handler(func=lambda m: m.text == "Новый вопрос")
    def new_question(message):
        q_index = random.randrange(len(QUESTIONS))
        bot.send_message(
            message.chat.id,
            QUESTIONS[q_index]["text"],
            reply_markup=answers_keyboard(q_index),
        )

    @bot.message_handler(commands=["score"])
    @bot.message_handler(func=lambda m: m.text == "Мой счёт")
    def show_score(message):
        session = get_session(message.chat.id)
        bot.send_message(
            message.chat.id,
            "Правильных ответов: %d из %d" % (session["score"], session["total"]),
        )

    @bot.callback_query_handler(func=lambda call: call.data.startswith("ans:"))
    def on_answer(call):
        _, q_text, a_text = call.data.split(":")
        q_index, chosen = int(q_text), int(a_text)
        question = QUESTIONS[q_index]
        session = get_session(call.message.chat.id)

        session["total"] += 1
        if chosen == question["answer"]:
            session["score"] += 1
            reply = "Верно!"
        else:
            reply = "Неверно. Правильный ответ: %s" % question["options"][question["answer"]]

        bot.answer_callback_query(call.id)
        # Убираем кнопки, чтобы на один вопрос нельзя было ответить дважды
        bot.edit_message_reply_markup(
            call.message.chat.id, call.message.message_id, reply_markup=None
        )
        bot.send_message(call.message.chat.id, reply)