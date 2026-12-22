import os
from flask import Flask, request
import telebot
from telebot import types

app = Flask(__name__)
TOKEN = os.environ.get("BOT_TOKEN")

bot = telebot.TeleBot(TOKEN) if TOKEN else None

def keyboard():
    m = types.InlineKeyboardMarkup(row_width=2)
    m.add(
        types.InlineKeyboardButton("🎬 YouTube Video", callback_data="yt"),
        types.InlineKeyboardButton("🎵 MP3 Gaan", callback_data="mp3"),
        types.InlineKeyboardButton("🤖 AI Chat", callback_data="ai"),
        types.InlineKeyboardButton("✍️ Chondo", callback_data="poem"),
        types.InlineKeyboardButton("📷 QR Code", callback_data="qr"),
        types.InlineKeyboardButton("🌦️ Weather", callback_data="weather"),
    )
    return m

if bot:
    @bot.message_handler(commands=['start'])
    def start(msg):
        bot.send_message(msg.chat.id, "Hey Boss! Ami Shanu's Magic 🪄", reply_markup=keyboard())

    @bot.callback_query_handler(func=lambda c: True)
    def cb(c):
        bot.send_message(c.message.chat.id, f"Tumi {c.data} chap diso boss!")

    @bot.message_handler(func=lambda m: True)
    def echo(msg):
        bot.send_message(msg.chat.id, f"Tumi bolso: {msg.text}", reply_markup=keyboard())

@app.route('/')
def home():
    return "Bot Active Boss!" if TOKEN else "BOT_TOKEN missing!"

@app.route('/', methods=['POST'])
def webhook():
    if bot:
        try:
            update = telebot.types.Update.de_json(request.get_data().decode("utf-8"))
            bot.process_new_updates([update])
        except Exception as e:
            print(e)
    return "ok", 200
