from datetime import datetime

import discord
from discord.ext import commands, tasks

from storage import load_data, save_data

DATA_FILE = "schedule.json"

# Data structure (schedule.json):
# [
#     {"name": "Final report", "date": "2026-12-05", "channel_id": 123456789, "notified": False}
# ]


class Schedule(commands.Cog):
    """Schedule commands and automatic reminders (Developer 4)"""

    def __init__(self, bot):
        self.bot = bot
        self.schedules = load_data(DATA_FILE, default=[])
        self.check_reminders.start()

    def cog_unload(self):
        self.check_reminders.cancel()

    def save(self):
        save_data(DATA_FILE, self.schedules)

    @commands.group(name="schedule", invoke_without_command=True)
    async def schedule(self, ctx, name: str = None):
        """!schedule : Show all schedules / !schedule "Schedule" : Show one schedule"""
        # TODO: Show schedules with D-Day
        # Hint: days_left = (schedule_date - datetime.now().date()).days
        await ctx.send("TODO: show schedules")

    @schedule.command(name="add")
    async def schedule_add(self, ctx, name: str, date: str):
        """!schedule add "Schedule" YYYY-MM-DD : Add a schedule"""
        # TODO: Check the date format with datetime.strptime(date, "%Y-%m-%d")
        #       (use try/except ValueError for wrong input)
        # TODO: Save {"name": name, "date": date, "channel_id": ctx.channel.id, "notified": False}
        await ctx.send("TODO: add a schedule")

    @schedule.command(name="delete")
    async def schedule_delete(self, ctx, name: str):
        """!schedule delete "Schedule" : Delete a schedule"""
        # TODO: Find the schedule by name, remove it, and self.save()
        await ctx.send("TODO: delete a schedule")

    @tasks.loop(hours=1)
    async def check_reminders(self):
        """Runs every hour and sends a reminder one day before each schedule."""
        # TODO: For each schedule that is 1 day away (D-1) and not notified yet:
        #       1. channel = self.bot.get_channel(schedule["channel_id"])
        #       2. await channel.send("@everyone ...",
        #              allowed_mentions=discord.AllowedMentions(everyone=True))
        #       3. Set "notified" to True and self.save()
        pass

    @check_reminders.before_loop
    async def before_check_reminders(self):
        await self.bot.wait_until_ready()


async def setup(bot):
    await bot.add_cog(Schedule(bot))