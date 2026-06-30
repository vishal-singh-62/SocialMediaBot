from telegram import Update
from telegram.ext import ContextTypes


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user.first_name

    await update.message.reply_text(
        f"👋 Hello {user}!\n\n"
        "🤖 Social Media Assistant is online."
    )