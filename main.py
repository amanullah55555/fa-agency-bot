from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
)
import os

BOT_TOKEN = os.getenv("8841178346:AAEA2V0eIPLrJI9m9oFs7jy2vc2PRViyIxQ")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 FA-AGENCY BOT\n\n"
        "Bot is Online ✅"
    )

def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))

    print("Bot Started...")
    app.run_polling()

if __name__ == "__main__":
    main()
