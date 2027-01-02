from telegram import bot
from data_files import INBOX_DATA
from telebot import types

@bot.message_handler(func=lambda m: m.text == "📩 Inbox")
def inbox_handler(msg):
    show_inbox(msg.chat.id)
    
    
def show_inbox(chat_id, message_id=None):
    messages_to_display = get_admin_messages()
    markup = types.InlineKeyboardMarkup()

    final_messages_display = ""

    if not messages_to_display:
        final_messages_display = "Your inbox is empty!"
    else:
        for message in messages_to_display:
            final_messages_display += f"📩 {message['header']}\n"
            markup.row(types.InlineKeyboardButton(
                message['header'],
                callback_data=f"adminmessage_{message['msgId']}"
            ))

    markup.row(types.InlineKeyboardButton(
        "📤 Send A message",
        callback_data="send_message"
    ))
    
    if message_id is None:
        bot.send_message(chat_id, final_messages_display, reply_markup=markup)
    else:
        bot.edit_message_text(
            chat_id=chat_id,
            message_id=message_id,
            text=final_messages_display,
            reply_markup=markup
        )
    
@bot.callback_query_handler(func=lambda call: call.data == "back_to_inbox")
def back_to_inbox(call):
    show_inbox(call.message.chat.id, call.message.message_id)
    bot.answer_callback_query(call.id)
    
@bot.callback_query_handler(func=lambda call: call.data == "send_message")
def not_implemented_send_messages(call):
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("⬅️ Back", callback_data="back_to_inbox"))
    
    bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id, text=f"[📤❌] You cant send messages yet. Coming soon!", reply_markup=markup)
    bot.answer_callback_query(call.id)
    
@bot.callback_query_handler(func=lambda call:call.data.startswith("adminmessage_"))
def open_admin_message(call):
    msg_id = int(call.data.split("_")[-1])
    
    for message in get_admin_messages():
        if message["msgId"] == msg_id:
            bot.answer_callback_query(call.id)
            
            try:
                sender_chat = bot.get_chat(message["senderId"])
                sender_username = sender_chat.username 
            except:
                sender_username = "Unknown"
                
            if not sender_username:
                sender_username = "Unknown"
                
            markup = types.InlineKeyboardMarkup()
            markup.add(types.InlineKeyboardButton("⬅️ Back", callback_data="back_to_inbox"))
            
            bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id, text=f"📩 {message["header"]}\n📅 {message["date"]}\n👤 {sender_username}\n\n{message["content"]}", reply_markup=markup)
            
    
    # if not message:
    #     bot.answer_callback_query(call.id, text="Message not found.", show_alert=False)
    
def get_admin_messages():
    messages = INBOX_DATA.get("adminMessages", [])
    
    # for message in messages:
    #     print(message["msgId"])
    #     print(message["date"])
    #     print(message["senderId"])
    #     print(message["header"])
    #     print(message["content"])
        
    return messages