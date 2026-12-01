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

        # checks whether the vote already exists, if does not exist, inform user
        if question not in self.votes:
            await ctx.send("This vote does not exist!")
            return

        # checks that the vote is still open, if not open, vote cannot happen
        if not self.votes[question]["is_open"]:
            await ctx.send("This vote has already ended!")
            return

        # checks that the selected option exists, if not, vote cannot happen
        if option not in self.votes[question]["options"]:
            await ctx.send("This option does not exist!")
            return

        # get user's Discord ID
        user_id = str(ctx.author.id)

        # removes the user's previous vote, if one exists
        for option_votes in self.votes[question]["options"].values():
            if user_id in option_votes:
                option_votes.remove(user_id)

        # adds the user's new vote
        self.votes[question]["options"][option].append(user_id)

        # saves updated vote
        self.save()

        await ctx.send(f"Your vote for {option} has been recorded!")


    
    @vote.command(name="create")
    async def vote_create(self, ctx, question: str, *options: str):
        """!vote create "Question" "Option1" "Option2" ... : Create a vote"""

        # checks that there are at least 2 vote options, if not, inform user of 2 option requirement
        if len(options) < 2:
            await ctx.send("You need at least 2 options to create a vote!")
            return

        # checks that a vote option with the same question doesn't already exist, prevent duplicates
        if question in self.votes:
            await ctx.send("A vote with this question already exists!")
            return

        # creates empty list for each vote option
        poll_options = {}

        for option in options:
            poll_options[option] = []

        # adds new vote to dictionary
        self.votes[question] = {
            "options": poll_options,
            "is_open": True
        }

        # saves vote
        self.save()

        await ctx.send(f"Vote created successfully: {question}")


    
    @vote.command(name="result")
    async def vote_result(self, ctx, question: str):
        """!vote result "Question" : Show the results of a vote"""

        # checks if the vote already exists
        if question not in self.votes:
            await ctx.send("This vote does not exist!")
            return

        # get the vote/poll information
        poll = self.votes[question]

        # building the message to display results
        result_message = f"Results for: {question}\n"

        # goes through each option and counts it's votes
        for option, voters in poll["options"].items():
            vote_count = len(voters)
            result_message += f"\n{option}: {vote_count} votes"

        # shows whether the vote option is closed or open
        if poll["is_open"]:
            result_message += "\n\nThis vote is still open."
        else:
            result_message += "\n\nThis vote has ended."

        # sends results to Discord
        await ctx.send(result_message)


    @vote.command(name="end")
    async def vote_end(self, ctx, question: str):
        """!vote end "Question" : End a vote"""

        # checks if vote is still open
        if question not in self.votes:
            await ctx.send("This vote does not exist!")
            return

        # gets the poll information
        poll = self.votes[question]

        # checks that the vote is still open
        if not poll["is_open"]:
            await ctx.send("This vote has already ended!")
            return

        # closes vote
        poll["is_open"] = False

        # saves the updated vote 
        self.save()

        # building final results message
        result_message = f"Final results for: {question}\n"

        # counts votes for each option
        for option, voters in poll["options"].items():
            vote_count = len(voters)
            result_message += f"\n{option}: {vote_count} votes"

        # sends final results
        await ctx.send(result_message)


async def setup(bot):
    await bot.add_cog(Vote(bot))