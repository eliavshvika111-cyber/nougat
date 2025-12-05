import discord
from discord.ext import commands
import os
import re
from datetime import timedelta
from aiohttp import web
import asyncio

# ---------- aiohttp Keep Alive Webserver ----------
async def handle(request):
    return web.Response(text="Bot running!")

async def start_webserver():
    app = web.Application()
    app.router.add_get('/', handle)
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, "0.0.0.0", 8080)
    await site.start()
# ---------------------------------------------------

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.presences = True

bot = commands.Bot(command_prefix="!", intents=intents)

INVITE_REGEX = r"(https?:\/\/)?(www\.)?(discord\.gg|discord\.com\/invite)\/[A-Za-z0-9]+"

@bot.event
async def on_ready():
    print(f"Bot is online as {bot.user}")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if re.search(INVITE_REGEX, message.content):
        try:
            await message.delete()
            duration = timedelta(minutes=30)
            await message.author.timeout(duration, reason="שליחת קישור לשרת דיסקורד אחר")
            print(f"Timed out {message.author} for sending a discord invite.")
        except Exception as e:
            print(f"Cannot timeout/delete message: {e}")

    await bot.process_commands(message)

async def main():
    await start_webserver()
    await bot.start(os.getenv("DISCORD_TOKEN"))

asyncio.run(main())