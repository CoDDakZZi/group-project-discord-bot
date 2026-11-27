from typing import Optional

import discord
from discord.ext import commands

from storage import load_data, save_data

DATA_FILE = "todo.json"

# Data structure (todo.json):
# {
#     "user_id": [
#         {"task": "Write the report", "done": False},
#         {"task": "Make slides", "done": True}
#     ]
# }


class Todo(commands.Cog):
    """To-do list commands (Developer 3)"""

    def __init__(self, bot):
        self.bot = bot
        self.todos = load_data(DATA_FILE, default={})

    def save(self):
        save_data(DATA_FILE, self.todos)

    @commands.group(name="todo", invoke_without_command=True)
    async def todo(self, ctx, member: Optional[discord.Member] = None):
        """!todo : Show my to-do list / !todo @member : Show a member's to-do list"""
        # TODO: If member is None, use ctx.author
        # TODO: Show the tasks with numbers (1, 2, 3...) and done status
        await ctx.send("TODO: show to-do list")

    @todo.command(name="all")
    async def todo_all(self, ctx):
        """!todo all : Show every member's to-do list"""
        # TODO: Show the to-do lists of all members
        await ctx.send("TODO: show all to-do lists")

    @todo.command(name="add")
    async def todo_add(self, ctx, member: Optional[discord.Member] = None, *, task: str):
        """!todo add "Task" / !todo add @member "Task" : Add a task"""
        # TODO: If member is None, use ctx.author
        # TODO: Remove the quotes from task: task.strip("\"")
        # TODO: Add {"task": task, "done": False} and self.save()
        await ctx.send("TODO: add a task")

    @todo.command(name="done")
    async def todo_done(self, ctx, member: Optional[discord.Member] = None, *, numbers: str):
        """!todo done 1 / !todo done 1,2,3 / !todo done @member 1 : Mark tasks as complete"""
        # TODO: Turn "1,2,3" into [1, 2, 3] (use try/except ValueError for wrong input)
        # TODO: Set "done" to True for those tasks and self.save()
        await ctx.send("TODO: mark tasks as complete")

    @todo.command(name="delete")
    async def todo_delete(self, ctx, member: Optional[discord.Member] = None, *, numbers: str):
        """!todo delete 1 / !todo delete 1,2,3 / !todo delete @member 1 : Delete tasks"""
        # TODO: Turn "1,2,3" into [1, 2, 3] (use try/except ValueError for wrong input)
        # TODO: Delete those tasks and self.save()
        # Hint: delete from the biggest number first so the numbers don't shift
        await ctx.send("TODO: delete tasks")


async def setup(bot):
    await bot.add_cog(Todo(bot))