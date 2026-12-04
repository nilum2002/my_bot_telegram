import os
from dotenv import load_dotenv
from telebot import types, TeleBot

load_dotenv()

BOT_TOKEN = os.environ.get('BOT_TOKEN')

bot = TeleBot(BOT_TOKEN)

def main_menu():
    keyboard = types.InlineKeyboardMarkup(row_width=2)

    status = types.InlineKeyboardButton(
        "About Me", callback_data="about_me"
    )

    settings = types.InlineKeyboardButton(
        "Ask a question", callback_data="ask"
    )

    start_btn = types.InlineKeyboardButton(
        "Portfolio", callback_data="web"
    )

    website = types.InlineKeyboardButton(
        "Git-Hub",
        url="https://github.com/nilum2002/"
    )

    keyboard.add(status, settings)
    keyboard.add(start_btn, website)
    # keyboard.add(website)

    return keyboard
    
def back_menu():
    keyboard = types.InlineKeyboardMarkup()

    keyboard.add(
        types.InlineKeyboardButton(
            "⬅️ Back", callback_data="back"
        )
    )

    return keyboard


bot.get_chat_menu_button

@bot.message_handler(commands=['start', 'hello'])
def start(message):

    bot.send_message(
        message.chat.id,
        "Welcome! Please select an option.",
        reply_markup=main_menu()
    )

 def send_welcome(message):

#     url = "https://www.mudali.page"
#     bot.reply_to(message, f"Hi, how are you doing?\nThis is Nilum's contact bot in Telegram and feel free to ask anything!\nMore details here:{url}")

# @bot.message_handler(func=lambda msg: True)
# def echo_all(message):
#     bot.reply_to(message, message.text)
@bot.callback_query_handler(func=lambda call: True)
def handle_button(call):
    url = "https://www.mudali.page"
    about_me_msg = f"Hi, how are you doing?\nThis is Nilum's contact bot in Telegram and feel free to ask anything!\nMore details here:{url}"

    bot.answer_callback_query(call.id)

    chat_id = call.message.chat.id

    if call.data == "about_me":
        bot.send_message(chat_id, about_me_msg, reply_markup = back_menu())
    elif call.data == "ask":
        bot.answer_callback_query(call.id)
        msg = bot.send_message(call.message.chat.id, "Enter your message")
        bot.register_next_step_handler(msg, test_func)
    elif call.data == "web":
        bot.send_message(chat_id, f"visit: {url}", reply_markup=back_menu())
    else :
        bot.send_message(chat_id, "Back to menu", reply_markup=main_menu())

def test_func(message):
    bot.send_message(message.chat.id, "Message_recived", reply_markup=back_menu())


bot.infinity_polling()
