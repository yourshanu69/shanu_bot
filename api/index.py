import os
from flask import Flask, request
app = Flask(__name__)

TOKEN = os.environ.get("BOT_TOKEN")

@app.route('/')
def home():
    if not TOKEN:
        return "BOT_TOKEN missing! Vercel e token dao boss!"
    return "Bot Active Boss!"

@app.route('/', methods=['POST'])
def webhook():
    import telebot
    bot = telebot.TeleBot(TOKEN)
    bot.process_new_updates([telebot.types.Update.de_json(request.stream.read().decode("utf-8"))])
    return "ok", 200

# Bot handlers alada kore
import telebot
from telebot import types
if TOKEN:
    bot = telebot.TeleBot(TOKEN)
    @bot.message_handler(commands=['start'])
    def start(message):
        bot.send_message(message.chat.id, "Hey Boss! Ami Shanu's Magic 🪄", reply_markup=types.InlineKeyboardMarkup())
