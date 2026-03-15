import telebot
import time

TOKEN = '8656716042:AAFBvNmGxAzmvmcj7vrLek7YfE8AI1y48Ag'
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(msg):
    bot.reply_to(msg, "✅ Бот работает на GitHub!")

print("Бот запущен...")
bot.infinity_polling()
