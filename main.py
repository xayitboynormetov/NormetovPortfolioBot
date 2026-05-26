import telebot
from telebot import types
import os
from dotenv import load_dotenv

# ENV yuklash
load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")

bot = telebot.TeleBot(TOKEN)

# START
@bot.message_handler(commands=['start'])
def start(message):

    keyboard = types.ReplyKeyboardMarkup(
        resize_keyboard=True
    )

    btn1 = types.KeyboardButton("👤 Men haqimda")
    btn2 = types.KeyboardButton("💻 Bilimlarim")
    btn3 = types.KeyboardButton("📂 Loyihalarim")
    btn4 = types.KeyboardButton("📞 Aloqa")

    keyboard.add(btn1, btn2)
    keyboard.add(btn3, btn4)

    text = """
Assalomu alaykum 👋

Men Normetov Xayitboy portfolio botimga xush kelibsiz 🤖

Quyidagi bo‘limlardan birini tanlang:
"""

    bot.send_message(
        message.chat.id,
        text,
        reply_markup=keyboard
    )

# MEN HAQIMDA
@bot.message_handler(func=lambda m: m.text == "👤 Men haqimda")
def about(message):

    text = """
👤 Ism: Normetov Xayitboy

📅 2011-yilda tug‘ilganman

🤖 Telegram botlar va turli loyihalar ustida ishlayman

💡 Python va texnologiyalarni o‘rganishni yoqtiraman

🚀 Texnologiyalar:
• HTML
• CSS
• JavaScript
• Python

📚 Hozirda frontend va Telegram bot dasturlashni o‘rganmoqdaman.
"""

    bot.send_message(message.chat.id, text)

# KONIKMALAR
@bot.message_handler(func=lambda m: m.text == "💻 Bilimlarim")
def skills(message):

    text = """
🛠 Mening ko‘nikmalarim:

✅ HTML
✅ CSS
✅ JavaScript
✅ Python
✅ Telegram Bot
"""

    bot.send_message(message.chat.id, text)

# LOYIHALAR
@bot.message_handler(func=lambda m: m.text == "📂 Loyihalarim")
def projects(message):

    text = """
📂 Loyihalarim

1️⃣ 🤖 Portfolio Bot
👤 Men haqimda ma'lumot beradi
🛠 Python, Telegram Bot API

2️⃣ 🔄 Kirill ↔ Lotin Bot
🔤 Matnlarni avtomatik o‘giradi
🛠 Python

3️⃣ 🎬 Kino Bot
🎥 Kino qidirish va yuborish
🛠 Aiogram

4️⃣ 🌐 Web App
📱 Telegram uchun mini web ilova
🛠 HTML, CSS, JavaScript
"""

    bot.send_message(message.chat.id, text)

# ALOQA
@bot.message_handler(func=lambda m: m.text == "📞 Aloqa")
def contact(message):

    text = """
📸 Instagram: normetov.392

📱 Telegram:
@normetov_392

📧 Gmail:
xayitboynormetov02@gmail.com
"""

    bot.send_message(message.chat.id, text)

print("Bot ishladi... 🚀")

bot.infinity_polling()


@bot.message_handler(func=lambda m: m.text == "Kontact")
def contact_handrel(message):
    text = "Aloqa" 

    keybord = types.InlineKeyboardMarkup()
    btn1 = types.InlineKeyboardButton("Telegram", url = "https://t.me/normetov_392")
    keybord.add(btn1)

    bot.send_message(message.chat.id, text, reply_markup=keybord)



# @bot.message_handler(func=lambda m: m.text == "💻 Bilimlarim")
# def skills_handrel(message):
#         text = """
# 🛠 Mening ko‘nikmalarim:

# ✅ HTML
# ✅ CSS
# ✅ JavaScript
# ✅ Python
# ✅ Telegram Bot
# """
#         bot.send_message(message.chat.id, text)


bot.infinity_polling()
