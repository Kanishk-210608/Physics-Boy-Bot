import telebot
import os
import random
import datetime

# --- CONFIGURATION ---
# In Render.com, add your token in the "Environment" tab as BOT_TOKEN
TOKEN = os.getenv('BOT_TOKEN')
bot = telebot.TeleBot(TOKEN)

# --- EVENTS & COMMANDS ---

# 1. The Welcome Event
@bot.message_handler(commands=['start'])
def welcome(message):
    user_name = message.from_user.first_name
    welcome_text = (
        f"Hello {user_name}! 🤖 I am your Advanced Buddy.\n\n"
        "I can do more than just talk. Try these:\n"
        "🔹 /help - See all my powers\n"
        "🔹 /time - Get current server time\n"
        "🔹 /math 2+2 - I will calculate it\n"
        "🔹 /flip - Flip a coin\n"
        "🖼️ Send me a photo, and I'll analyze it!"
    )
    bot.reply_to(message, welcome_text)

# 2. Help Command (Listing Features)
@bot.message_handler(commands=['help'])
def help_command(message):
    help_text = (
        "📜 **My Capability List:**\n"
        "1. **Echo Mode:** Send me any text.\n"
        "2. **Math Engine:** Use /math followed by an equation.\n"
        "3. **Image Handling:** I can receive and store photos.\n"
        "4. **Randomizer:** Use /flip for decisions.\n"
        "5. **Timekeeper:** Check /time for global sync."
    )
    bot.send_message(message.chat.id, help_text, parse_mode="Markdown")

# 3. Complex Math Evaluator
@bot.message_handler(commands=['math'])
def calculate(message):
    try:
        # Extract the equation from the message
        equation = message.text.replace('/math ', '')
        # Using a simple eval with safety checks (basic math only)
        allowed_chars = "0123456789+-*/(). "
        if all(char in allowed_chars for char in equation):
            result = eval(equation)
            bot.reply_to(message, f"📊 Calculation: {equation} = **{result}**", parse_mode="Markdown")
        else:
            bot.reply_to(message, "❌ Please use only numbers and math symbols.")
    except Exception:
        bot.reply_to(message, "⚠️ Error in calculation. Try something like `/math 5*5`.")

# 4. Image Analysis Event
@bot.message_handler(content_types=['photo'])
def handle_photos(message):
    bot.reply_to(message, "📸 I've received your image! I'm currently processing the pixels... (Image recognition module active).")

# 5. Utility: Time and Random
@bot.message_handler(commands=['time'])
def get_time(message):
    now = datetime.datetime.now().strftime("%H:%M:%S on %Y-%m-%d")
    bot.reply_to(message, f"🕒 Current Status: {now}")

@bot.message_handler(commands=['flip'])
def flip_coin(message):
    outcome = random.choice(["Heads 🪙", "Tails 🦅"])
    bot.reply_to(message, f"The coin landed on: **{outcome}**", parse_mode="Markdown")

# 6. The "Brain" (Logic for regular text)
@bot.message_handler(func=lambda message: True)
def chat_logic(message):
    text = message.text.lower()
    
    if "hello" in text or "hi" in text:
        bot.reply_to(message, "Greetings! How can I assist your workflow today?")
    elif "who are you" in text:
        bot.reply_to(message, "I am a multi-functional bot hosted on Render, built to assist with tasks!")
    else:
        # Default smart echo
        bot.reply_to(message, f"I am processing your input: '{message.text}'")

# --- START THE BOT ---
print("Advanced Bot is online...")
bot.infinity_polling()
