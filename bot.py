import os
from pyrogram import Client, filters
from dotenv import load_dotenv

load_dotenv()

API_ID = int(os.getenv("API_ID"))
API_HASH = os.getenv("API_HASH")
BOT_TOKEN = os.getenv("BOT_TOKEN")

app = Client(
    "PA_MUSIC_BOT",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)

@app.on_message(filters.command("start"))
async def start(client, message):
    await message.reply_text(
        "🎵 Welcome to PA MUSIC BOT!\n\n"
        "Your music assistant is ready.\n"
        "Use /help to see commands."
    )

@app.on_message(filters.command("help"))
async def help_command(client, message):
    await message.reply_text(
        "🎧 PA MUSIC BOT COMMANDS\n\n"
        "/start - Start Bot\n"
        "/help - Help Menu\n"
        "/ping - Check Bot Status"
    )

@app.on_message(filters.command("ping"))
async def ping(client, message):
    await message.reply_text("🟢 PA MUSIC BOT IS ALIVE!")

print("PA MUSIC BOT STARTING...")
app.run()
