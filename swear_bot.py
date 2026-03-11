from telegram import __version__ as tg_version
from telegram.ext import Application, CommandHandler, MessageHandler, filters
from telegram import Update

print(f"Using telegram library version: {tg_version}")

def load_swear_words(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        return [line.strip() for line in file if line.strip()]

SWEAR_WORDS = load_swear_words('swear_words.txt')

async def handle_message(update: Update, context):
    if update.message:
        text = update.message.text.lower()
        try:
            if any(word in text for word in SWEAR_WORDS):
                await update.message.delete()

                chat_id = update.message.chat.id
                await context.bot.send_message(chat_id, "Пожалуйста, не используйте нецензурную лексику.")
            else:
                await update.message.reply_text("Спасибо за вежливость!")
        except Exception as e:
            print(f"Error while replying or deleting message: {e}")
    else:
        print("No message found in the update.")

async def start(update: Update, context):
    if update.message:
        await update.message.reply_text("Привет! Я бот, который отслеживает ненормативную лексику. Напишите мне сообщение!")

def main():
    bot_token = "7781488861:AAEgDf9N1DOeSc-sPfOXL-6AUO9lh4b1pUE"

    application = Application.builder().token(bot_token).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    application.run_polling()

if __name__ == "__main__":
    main()
