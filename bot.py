import os
import telebot

BOT_TOKEN = os.environ.get('BOT_TOKEN')
ADMIN_USERNAME = os.environ.get('ADMIN_USERNAME')

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    markup = telebot.types.InlineKeyboardMarkup()
    btn = telebot.types.InlineKeyboardButton('GET STARTED 🔥', url=f'https://t.me/{ADMIN_USERNAME}')
    markup.add(btn)
    bot.send_message(message.chat.id,
        "Hey! 👋 Glad you're here — you found us for a reason. 👀\n\n"
        "OWL PICKS 🦉 — a team that analyzes matches every single day so you don't have to.\n\n"
        "People come to us skeptical. They leave satisfied. 💰\n\n"
        "Hit the button below and I'll reach out personally. 🔥",
        reply_markup=markup)

bot.infinity_polling()