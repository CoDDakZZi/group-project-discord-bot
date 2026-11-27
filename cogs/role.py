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

    @commands.group(name="role", invoke_without_command=True)
    async def role(self, ctx):
        """!role : Show every member's role"""
        # TODO: Show each member's name and roles
        # Hint: ctx.guild.get_member(int(user_id)) gives you the member
        await ctx.send("TODO: show all roles")

    @role.command(name="add")
    async def role_add(self, ctx, member: Optional[discord.Member] = None, *, role_name: str):
        """!role add "Role" / !role add @member "Role" : Add a role"""
        # TODO: If member is None, use ctx.author
        # TODO: Add role_name to the member's role list and self.save()
        await ctx.send("TODO: add a role")

    @role.command(name="delete")
    async def role_delete(self, ctx, member: Optional[discord.Member] = None, *, role_name: str):
        """!role delete "Role" / !role delete @member "Role" : Remove a role"""
        # TODO: If member is None, use ctx.author
        # TODO: Remove role_name from the member's role list and self.save()
        await ctx.send("TODO: delete a role")


async def setup(bot):
    await bot.add_cog(Role(bot))