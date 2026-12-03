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

        # uses the command author if no member is specified
        if member is None:
            member = ctx.author

        # gets the user's ID and their list of tasks
        user_id = str(member.id)
        tasks = self.todos.get(user_id, [])

        # checks if the user has any tasks
        if len(tasks) == 0:
            await ctx.send("There are no tasks.")
            return

        message = f"**{member.display_name}'s To-do List**\n"

        # goes through each task and shows its number and status
        for i, task in enumerate(tasks, start=1):

            # checks if the task is completed
            if task["done"]:
                status = "✅"
            else:
                status = "⬜"

            message += f"{i}. {status} {task['task']}\n"

        await ctx.send(message)

    @todo.command(name="all")
    async def todo_all(self, ctx):
        """!todo all : Show every member's to-do list"""

        # checks if the command is used inside a server
        if ctx.guild is None:
            await ctx.send("Use this command in a server.")
            return

        message = "**All To-do Lists**\n"
        found = False

        # goes through all users and their tasks
        for user_id, tasks in self.todos.items():

            # gets the member using their Discord ID
            member = ctx.guild.get_member(int(user_id))

            # skips users who are not found or have no tasks
            if member is None or len(tasks) == 0:
                continue

            found = True
            message += f"\n**{member.display_name}**\n"

            # goes through each member's tasks
            for i, task in enumerate(tasks, start=1):

                if task["done"]:
                    status = "✅"
                else:
                    status = "⬜"

                message += f"{i}. {status} {task['task']}\n"

        # sends the lists if any tasks were found
        if found:
            await ctx.send(message)
        else:
            await ctx.send("There are no tasks.")

    @todo.command(name="add")
    async def todo_add(self, ctx, member: Optional[discord.Member] = None, *, task: str):
        """!todo add "Task" / !todo add @member "Task" : Add a task"""

        # uses the command author if no member is specified
        if member is None:
            member = ctx.author

        user_id = str(member.id)

        # removes extra spaces and quotation marks
        task = task.strip()
        task = task.strip('"')
        task = task.strip()

        # checks if the task is empty
        if task == "":
            await ctx.send("Please enter a task.")
            return

        # creates an empty list if the user has no task list yet
        if user_id not in self.todos:
            self.todos[user_id] = []

        # creates a new task that is not completed
        new_task = {"task": task, "done": False}

        # adds the new task to the user's list
        self.todos[user_id].append(new_task)

        # saves the updated task list
        self.save()

        await ctx.send(f"Task added for {member.display_name}: {task}")

    @todo.command(name="done")
    async def todo_done(self, ctx, member: Optional[discord.Member] = None, *, numbers: str):
        """!todo done 1 / !todo done 1,2,3 / !todo done @member 1 : Mark tasks as complete"""

        # uses the command author if no member is specified
        if member is None:
            member = ctx.author

        user_id = str(member.id)
        tasks = self.todos.get(user_id, [])

        # checks if the user has any tasks
        if len(tasks) == 0:
            await ctx.send("There are no tasks.")
            return

        number_list = []

        # separates the numbers by commas and converts them to integers
        try:
            for n in numbers.split(","):
                number_list.append(int(n))

        # handles invalid input such as letters
        except ValueError:
            await ctx.send("Please enter valid numbers.")
            return

        # checks if all task numbers are valid
        for n in number_list:
            if n < 1 or n > len(tasks):
                await ctx.send(f"Task {n} does not exist.")
                return

        # marks the selected tasks as complete
        # subtracts 1 because list indexes start at 0
        for n in number_list:
            tasks[n - 1]["done"] = True

        # saves the updated tasks
        self.save()

        await ctx.send("Tasks marked as complete.")

    @todo.command(name="delete")
    async def todo_delete(self, ctx, member: Optional[discord.Member] = None, *, numbers: str):
        """!todo delete 1 / !todo delete 1,2,3 / !todo delete @member 1 : Delete tasks"""

        # uses the command author if no member is specified
        if member is None:
            member = ctx.author

        user_id = str(member.id)
        tasks = self.todos.get(user_id, [])

        # checks if the user has any tasks
        if len(tasks) == 0:
            await ctx.send("There are no tasks.")
            return

        number_list = []

        # separates the numbers by commas and converts them to integers
        try:
            for n in numbers.split(","):
                number_list.append(int(n))

        # handles invalid input
        except ValueError:
            await ctx.send("Please enter valid numbers.")
            return

        # checks if all task numbers are valid
        for n in number_list:
            if n < 1 or n > len(tasks):
                await ctx.send(f"Task {n} does not exist.")
                return

        # removes duplicate numbers
        number_list = set(number_list)

        # sorts from highest to lowest to avoid problems with indexes
        number_list = sorted(number_list, reverse=True)

        # deletes the selected tasks
        for n in number_list:
            del tasks[n - 1]

        # saves the updated task list
        self.save()

        await ctx.send("Tasks deleted.")


async def setup(bot):
    await bot.add_cog(Todo(bot))