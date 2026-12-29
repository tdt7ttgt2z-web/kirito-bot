import asyncio
import os
from zarpa.anarchy import AnarchyBot

TOKEN = os.environ["ANARCHY_BOT_TOKEN"]

bot = AnarchyBot(TOKEN, cursor_file="cursor.txt")

@bot.command("hello")
async def hello(event):
    await bot.send(
        event.thread_id,
        "⚔️ Hello! I'm KiritoBot. Nice to meet you!"
    )

@bot.command("ping")
async def ping(event):
    await bot.send(event.thread_id, "🏓 Pong! KiritoBot is online!")

asyncio.run(bot.run())
