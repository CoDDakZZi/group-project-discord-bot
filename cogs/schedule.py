from datetime import datetime

import discord
from discord.ext import commands, tasks

from storage import load_data, save_data

DATA_FILE = "schedule.json"
DATE_FORMAT = "%Y-%m-%d"

# Data structure (schedule.json):
# [
#     {"name": "Final report", "date": "2026-12-05", "channel_id": 123456789, "notified": False}
# ]


class Schedule(commands.Cog):
    """Schedule commands and automatic reminders (Developer 1)"""

    def __init__(self, bot):
        self.bot = bot
        self.schedules = load_data(DATA_FILE, default=[])
        self.check_reminders.start()

    def cog_unload(self):
        self.check_reminders.cancel()

    def save(self):
        save_data(DATA_FILE, self.schedules)

    def parse_date(self, date_text):
        """Turn "YYYY-MM-DD" into a date. Return None if the format is wrong."""
        try:
            return datetime.strptime(date_text, DATE_FORMAT).date()
        except ValueError:
            return None

    def days_left(self, item):
        """Return how many days are left until the schedule (negative if it has passed)."""
        schedule_date = self.parse_date(item["date"])
        return (schedule_date - datetime.now().date()).days

    def format_d_day(self, days):
        """Turn the number of days left into D-Day text (e.g. D-3, D-Day, D+2)."""
        if days > 0:
            return f"D-{days}"
        if days == 0:
            return "D-Day"
        return f"D+{-days}"

    def format_schedule(self, item):
        """Return one schedule as a line of text with its D-Day."""
        name = item["name"]
        date = item["date"]
        d_day = self.format_d_day(self.days_left(item))
        return f"**{name}** ({date}) {d_day}"

    def find_schedule(self, name):
        """Find a schedule by its name. Return None if it doesn't exist."""
        for item in self.schedules:
            if item["name"] == name:
                return item
        return None

    @commands.group(name="schedule", invoke_without_command=True)
    async def schedule(self, ctx, name: str = None):
        """!schedule : Show all schedules / !schedule "Schedule" : Show one schedule"""

        # shows one schedule if a name is given
        if name is not None:
            item = self.find_schedule(name)
            if item is None:
                await ctx.send(f"Schedule not found: {name}")
                return
            await ctx.send(f"📅 {self.format_schedule(item)}")
            return

        # checks if there are any schedules
        if not self.schedules:
            await ctx.send("There are no schedules.")
            return

        # shows all schedules, closest date first
        sorted_schedules = sorted(self.schedules, key=lambda item: item["date"])
        message = "**📅 Schedules**\n"
        for item in sorted_schedules:
            message += f"- {self.format_schedule(item)}\n"
        await ctx.send(message)

    @schedule.command(name="add")
    async def schedule_add(self, ctx, name: str, date: str):
        """!schedule add "Schedule" YYYY-MM-DD : Add a schedule"""

        # checks the date format
        schedule_date = self.parse_date(date)
        if schedule_date is None:
            await ctx.send("Please use the date format YYYY-MM-DD")
            return

        # checks that the date has not already passed
        if schedule_date < datetime.now().date():
            await ctx.send("This date has already passed.")
            return

        # checks that a schedule with the same name doesn't already exist
        if self.find_schedule(name) is not None:
            await ctx.send(f"A schedule named \"{name}\" already exists.")
            return

        # saves the date in the same format (e.g. 2026-12-5 -> 2026-12-05)
        new_item = {
            "name": name,
            "date": schedule_date.strftime(DATE_FORMAT),
            "channel_id": ctx.channel.id,
            "notified": False,
        }
        self.schedules.append(new_item)
        self.save()

        await ctx.send(f"📅 Schedule added: {self.format_schedule(new_item)}")

        # sends a reminder right away if the schedule is today or tomorrow
        await self.send_due_reminders()

    @schedule.command(name="delete")
    async def schedule_delete(self, ctx, name: str):
        """!schedule delete "Schedule" : Delete a schedule"""

        item = self.find_schedule(name)
        if item is None:
            await ctx.send(f"Schedule not found: {name}")
            return

        self.schedules.remove(item)
        self.save()

        await ctx.send(f"🗑️ Schedule deleted: {name}")

    # ---------- Automatic reminders ----------

    async def send_due_reminders(self):
        """Send a reminder for schedules that are due today or tomorrow and not notified yet."""
        changed = False

        for item in self.schedules:
            # skips schedules that already got a reminder
            if item["notified"]:
                continue

            # only reminds one day before (D-1) or on the day (D-Day)
            days = self.days_left(item)
            if days not in (0, 1):
                continue

            # skips if the channel can't be found (e.g. it was deleted)
            channel = self.bot.get_channel(item["channel_id"])
            if channel is None:
                continue

            name = item["name"]
            date = item["date"]
            when = "tomorrow" if days == 1 else "today"

            try:
                await channel.send(
                    f"@everyone ⏰ Reminder: {name} is due {when} ({date})!",
                    allowed_mentions=discord.AllowedMentions(everyone=True),
                )
            except discord.HTTPException as error:
                print(f"Failed to send reminder for {name}: {error}")
                continue

            item["notified"] = True
            changed = True

        if changed:
            self.save()

    @tasks.loop(hours=1)
    async def check_reminders(self):
        """Runs every hour and sends reminders for upcoming schedules."""
        await self.send_due_reminders()

    @check_reminders.before_loop
    async def before_check_reminders(self):
        await self.bot.wait_until_ready()


async def setup(bot):
    await bot.add_cog(Schedule(bot))