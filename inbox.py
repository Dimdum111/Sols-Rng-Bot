from telegram import TOKEN, bot
from data_files import INBOX_DATA
from telebot import types

@bot.message_handler(func=lambda m: m.text == "📩 Inbox")
def inbox_handler(msg):
    markup = types.InlineKeyboardMarkup()
    
    markup.row(
        types.InlineKeyboardButton("📤 Send A message", callback_data="send_message")
    )
    
    bot.send_message(msg.chat.id, "Your inbox is empty.", reply_markup=markup)
    
def get_admin_messages():
    messages = INBOX_DATA.get("adminMessages", [])
    
    for message in messages:
        print(message["msgId"])
        print(message["date"])
        print(message["senderId"])
        print(message["header"])
        print(message["content"])