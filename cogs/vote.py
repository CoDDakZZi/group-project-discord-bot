import discord
from discord.ext import commands

from storage import load_data, save_data

DATA_FILE = "vote.json"

# Data structure (vote.json):
# {
#     "Which topic?": {
#         "options": {"Discord bot": ["user_id1", "user_id2"], "Web game": []},
#         "is_open": True
#     }
# }


class Vote(commands.Cog):
    """Vote commands (Developer 2)"""

    def __init__(self, bot):
        self.bot = bot
        self.votes = load_data(DATA_FILE, default={})

    def save(self):
        save_data(DATA_FILE, self.votes)

    @commands.group(name="vote", invoke_without_command=True)
    async def vote(self, ctx, question: str, option: str):
        """!vote "Question" "Option" : Cast your vote"""
        # TODO: Check that the vote exists and is still open
        # TODO: Check that the option exists
        # TODO: Remove the user's previous vote (if any), then add the new vote
        # TODO: self.save()
        await ctx.send("TODO: cast a vote")

    @vote.command(name="create")
    async def vote_create(self, ctx, question: str, *options: str):
        """!vote create "Question" "Option1" "Option2" ... : Create a vote"""
        # TODO: Check that there are at least 2 options
        # TODO: Check that a vote with the same question doesn't already exist
        # TODO: Add the new vote to self.votes and self.save()
        await ctx.send("TODO: create a vote")

    @vote.command(name="result")
    async def vote_result(self, ctx, question: str):
        """!vote result "Question" : Show the results of a vote"""
        # TODO: Show the number of votes for each option
        await ctx.send("TODO: show vote result")

    @vote.command(name="end")
    async def vote_end(self, ctx, question: str):
        """!vote end "Question" : End a vote"""
        # TODO: Set "is_open" to False, self.save(), and show the final result
        await ctx.send("TODO: end a vote")


async def setup(bot):
    await bot.add_cog(Vote(bot))