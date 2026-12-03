from typing import Optional

import discord
from discord.ext import commands

from storage import load_data, save_data

DATA_FILE = "role.json"

# Data structure (role.json):
# {
#     "user_id": ["Developer 1", "Presenter"]
# }


class Role(commands.Cog):
    """Role commands (Developer 4)"""

    def __init__(self, bot):
        self.bot = bot
        self.roles = load_data(DATA_FILE, default={})

    def save(self):
        save_data(DATA_FILE, self.roles)

    def clean_role_name(self, role_name):
        """Remove extra spaces and quotation marks around the role name."""
        return role_name.strip().strip("\"").strip()

    def find_role(self, role_list, role_name):
        """Find a role in the list. Return None if it doesn't exist."""
        for role in role_list:
            if role.lower() == role_name.lower():
                return role
        return None

    @commands.group(name="role", invoke_without_command=True)
    async def role(self, ctx, member: Optional[discord.Member] = None):
        """!role : Show every member's role / !role @member : Show a member's role"""

        # checks if the command is used inside a server
        if ctx.guild is None:
            await ctx.send("Use this command in a server.")
            return

        # shows only one member's roles if a member is specified
        if member is not None:
            role_list = self.roles.get(str(member.id), [])

            if not role_list:
                await ctx.send(f"{member.display_name} has no roles yet.")
                return

            roles_text = ", ".join(role_list)
            await ctx.send(f"👥 {member.display_name}: {roles_text}")
            return

        message = "👥 Team Roles\n"
        found = False

        # goes through all users and their roles
        for user_id, role_list in self.roles.items():

            # gets the member using their Discord ID
            member = ctx.guild.get_member(int(user_id))

            # skips users who are not found or have no roles
            if member is None or not role_list:
                continue

            found = True
            roles_text = ", ".join(role_list)
            message += f"- {member.display_name}: {roles_text}\n"

        if found:
            await ctx.send(message)
        else:
            await ctx.send("No roles have been assigned yet.")

    @role.command(name="add")
    async def role_add(self, ctx, member: Optional[discord.Member] = None, *, role_name: str):
        """!role add "Role" / !role add @member "Role" : Add a role"""

        # uses the command author if no member is specified
        if member is None:
            member = ctx.author

        role_name = self.clean_role_name(role_name)

        # checks if the role name is empty
        if role_name == "":
            await ctx.send("Please enter a role name.")
            return

        user_id = str(member.id)

        # creates an empty list if the member has no roles yet
        if user_id not in self.roles:
            self.roles[user_id] = []

        # checks that the member doesn't already have this role
        if self.find_role(self.roles[user_id], role_name) is not None:
            await ctx.send(f"{member.display_name} already has the role: {role_name}")
            return

        self.roles[user_id].append(role_name)
        self.save()

        await ctx.send(f"Role added for {member.display_name}: {role_name}")

    @role.command(name="delete")
    async def role_delete(self, ctx, member: Optional[discord.Member] = None, *, role_name: str):
        """!role delete "Role" / !role delete @member "Role" : Remove a role"""

        # uses the command author if no member is specified
        if member is None:
            member = ctx.author

        role_name = self.clean_role_name(role_name)
        user_id = str(member.id)
        role_list = self.roles.get(user_id, [])

        # checks that the member has this role
        existing_role = self.find_role(role_list, role_name)
        if existing_role is None:
            await ctx.send(f"{member.display_name} doesn't have the role: {role_name}")
            return

        role_list.remove(existing_role)

        # removes the member from the data if they have no roles left
        if not role_list:
            del self.roles[user_id]

        self.save()

        await ctx.send(f"Role removed from {member.display_name}: {existing_role}")


async def setup(bot):
    await bot.add_cog(Role(bot))
