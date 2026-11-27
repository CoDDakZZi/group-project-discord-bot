from datetime import datetime

import discord
from discord.ext import commands

from storage import load_data, save_data

DATA_FILE = "announcement.json"

# Data structure (announcement.json):
# [
#     {"message": "Meeting at 3 PM", "author_id": "123456789", "created_at": "2026-11-27 18:30"},
#     ...
# ]


class Announcement(commands.Cog):
    """Announcement commands (Developer 1)"""

    def __init__(self, bot):
        self.bot = bot
        self.announcements = load_data(DATA_FILE, default=[])

    def save(self):
        save_data(DATA_FILE, self.announcements)

    @commands.group(name="announcement", invoke_without_command=True)
    async def announcement(self, ctx):
        """!announcement : Show all announcements"""
        if not self.announcements:
            await ctx.send("There are no announcements yet.")
            return

        embed = discord.Embed(title="📢 Announcements", color=discord.Color.orange())
        for number, item in enumerate(self.announcements, start=1):
            created_at = item["created_at"]
            embed.add_field(name=f"{number}. ({created_at})", value=item["message"], inline=False)
        await ctx.send(embed=embed)

    @announcement.command(name="add")
    async def announcement_add(self, ctx, *, message: str):
        """!announcement add "Message" : Post an announcement"""
        message = message.strip("\"")
        new_item = {
            "message": message,
            "author_id": str(ctx.author.id),
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        }
        self.announcements.append(new_item)
        self.save()
        await ctx.send(f"📢 New announcement: {message}")

    @announcement.command(name="delete")
    async def announcement_delete(self, ctx, *, target: str):
        """!announcement delete "Message" or !announcement delete 1 : Delete an announcement"""
        target = target.strip("\"")
        removed = None

        if target.isdigit():
            index = int(target) - 1
            if 0 <= index < len(self.announcements):
                removed = self.announcements.pop(index)
        else:
            for item in self.announcements:
                if item["message"] == target:
                    removed = item
                    self.announcements.remove(item)
                    break

        if removed is None:
            await ctx.send("Announcement not found. Check `!announcement` for the list.")
            return

        self.save()
        await ctx.send(f"🗑️ Deleted announcement: {removed['message']}")


async def setup(bot):
    await bot.add_cog(Announcement(bot))