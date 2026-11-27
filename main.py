import os

import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

# Each feature lives in its own file inside the cogs folder
EXTENSIONS = [
    "cogs.vote",
    "cogs.todo",
    "cogs.role",
    "cogs.schedule",
    "cogs.announcement",
]

intents = discord.Intents.default()
intents.message_content = True
intents.members = True


class GroupProjectBot(commands.Bot):
    def __init__(self):
        super().__init__(command_prefix="!", intents=intents, help_command=None)

    async def setup_hook(self):
        for extension in EXTENSIONS:
            try:
                await self.load_extension(extension)
                print(f"Loaded: {extension}")
            except commands.ExtensionNotFound:
                print(f"Skipped (file not found): {extension}")
            except Exception as error:
                print(f"Failed to load {extension}: {error}")

    async def on_ready(self):
        print(f"Logged in as {self.user}")

    async def on_command_error(self, ctx, error):
        if isinstance(error, commands.CommandNotFound):
            await ctx.send("Unknown command. Type `!help` to see all commands.")
        elif isinstance(error, commands.MissingRequiredArgument):
            await ctx.send(f"Missing argument: `{error.param.name}`. Type `!help` for usage.")
        else:
            await ctx.send("Something went wrong. Please try again.")
            print(f"Error in {ctx.command}: {error}")


bot = GroupProjectBot()


@bot.command(name="help")
async def help_command(ctx):
    embed = discord.Embed(
        title="Group Project Management Bot",
        description="Here are all available commands.",
        color=discord.Color.blue(),
    )
    embed.add_field(name="🗳️ Vote", value="`!vote create` `!vote` `!vote result` `!vote end`", inline=False)
    embed.add_field(name="✅ To-Do List", value="`!todo` `!todo all` `!todo add` `!todo done` `!todo delete`", inline=False)
    embed.add_field(name="👥 Role", value="`!role` `!role add` `!role delete`", inline=False)
    embed.add_field(name="📅 Schedule", value="`!schedule` `!schedule add` `!schedule delete`", inline=False)
    embed.add_field(name="📢 Announcement", value="`!announcement` `!announcement add` `!announcement delete`", inline=False)
    await ctx.send(embed=embed)


if __name__ == "__main__":
    if not TOKEN:
        print("DISCORD_TOKEN is missing. Check your .env file.")
    else:
        bot.run(TOKEN)