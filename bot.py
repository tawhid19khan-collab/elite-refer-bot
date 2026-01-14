import telebot
import json
import os

TOKEN = "8573910342:AAFFQGlzWvoyDvdbdbqymMD6ftSs94JZjJg"

bot = telebot.TeleBot(TOKEN)

if not os.path.exists("users.json"):
    with open("users.json", "w") as f:
        json.dump([], f)

def save_user(uid):
    with open("users.json", "r+") as f:
        users = json.load(f)
        if uid not in users:
            users.append(uid)
            f.seek(0)
            json.dump(users, f)

@bot.message_handler(commands=['start'])
def start(message):
    save_user(message.chat.id)
    markup = telebot.types.InlineKeyboardMarkup()
    markup.row(
        telebot.types.InlineKeyboardButton("💼 Job Details", callback_data="job"),
        telebot.types.InlineKeyboardButton("💰 Income", callback_data="income")
    )
    markup.row(
        telebot.types.InlineKeyboardButton("💳 Payment", callback_data="payment"),
        telebot.types.InlineKeyboardButton("📞 Support", callback_data="support")
    )
    bot.send_message(
        message.chat.id,
        "👋 Welcome to Elite Refer Official\n\n"
        "💼 Job: Member Add\n"
        "💰 Earn Per Member\n"
        "✅ 100% Automated System",
        reply_markup=markup
    )

@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    if call.data == "job":
        bot.send_message(call.message.chat.id,
        "💼 Job Details\n\n"
        "• Add members\n"
        "• Per member 10৳")

    elif call.data == "income":
        bot.send_message(call.message.chat.id,
        "💰 Income System\n\n"
        "• 10৳ per member\n"
        "• Minimum withdraw 50৳")

    elif call.data == "payment":
        bot.send_message(call.message.chat.id,
        "💳 Payment Method\n\n"
        "bKash / Nagad")

    elif call.data == "support":
        bot.send_message(call.message.chat.id,
        "📞 Support\n\n"
        "@YourUsername")

bot.infinity_polling()
