import telebot
import time

TOKEN = '8656716042:AAFBvNmGxAzmvmcj7vrLek7YfE8AI1y48Ag'
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(msg):
    bot.reply_to(msg, "✅ Бот работает на GitHub!")

@bot.message_handler(func=lambda m: True)
def echo(msg):
    bot.reply_to(msg, f"Ты написал: {msg.text}")

print("✅ Бот запущен!")
while True:
    try:
        bot.infinity_polling(timeout=60)
    except:
        time.sleep(5)
