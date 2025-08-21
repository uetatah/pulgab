import telebot
import os

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def send_welcome(message):
    bot.reply_to(message, "🌸 Oii princesa Pulguinha, seu bot tá vivooo no Telegram 👿")

@bot.message_handler(func=lambda msg: True)
def echo_all(message):
    bot.reply_to(message, f"Você disse: {message.text}")

print("👿🌸 Bot da Pulguinha rodando no Railway...")
bot.infinity_polling()
