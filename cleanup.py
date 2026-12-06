import asyncio
import os
import discord

TOKEN = os.environ["DISCORD_BOT_TOKEN"]
CHANNEL_ID = 1576978984741372004
MY_USER_ID = 1469666195031593114

intents = discord.Intents.default()
intents.messages = True
intents.message_content = True

client = discord.Client(intents=intents)


@client.event
async def on_ready():
  try:
    channel = client.get_channel(CHANNEL_ID) or await client.fetch_channel(
        CHANNEL_ID
    )
    async for msg in channel.history(limit=50):
      if msg.author.id != MY_USER_ID:
        try:
          await msg.delete()
          await asyncio.sleep(0.5)
        except discord.Forbidden:
          pass
        except discord.HTTPException:
          pass
  finally:
    await client.close()


client.run(TOKEN)
