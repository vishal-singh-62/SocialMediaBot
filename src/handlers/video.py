from telegram import Update
from telegram.ext import ContextTypes
import os

user_videos = {}
user_titles = {}


async def receive_video(update: Update, context: ContextTypes.DEFAULT_TYPE):
    video = update.message.video

    if not video:
        return

    file = await context.bot.get_file(video.file_id)

    os.makedirs("uploads", exist_ok=True)

    file_path = f"uploads/{video.file_unique_id}.mp4"

    await file.download_to_drive(file_path)

    user_videos[update.effective_user.id] = file_path

    await update.message.reply_text(
        "📥 Video received.\n\nNow send the YouTube title."
    )


async def receive_title(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    if user_id not in user_videos:
        return

    title = update.message.text
    
    if user_id in user_titles:
        return


    user_titles[user_id] = title

    await update.message.reply_text(
        "Choose privacy:\n\npublic\nprivate\nunlisted"
    )

async def receive_privacy(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    if user_id not in user_videos:
        return

    privacy = update.message.text.lower()

    if privacy not in ["public", "private", "unlisted"]:
        await update.message.reply_text(
            "Please choose:\npublic\nprivate\nunlisted"
        )
        return

    file_path = user_videos[user_id]
    title = user_titles[user_id]

    await update.message.reply_text(
        "☁ Uploading to YouTube..."
    )

    from services.youtube import upload_video

    try:
        video_url = upload_video(
            file_path,
            title,
            privacy
        )

        await update.message.reply_text(
            f"✅ Upload Successful!\n\n{video_url}"
        )

        os.remove(file_path)

    except Exception as e:
        await update.message.reply_text(
            f"❌ Upload Failed:\n{str(e)}"
        )

    del user_videos[user_id]
    del user_titles[user_id]