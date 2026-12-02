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
        
    def build_result_message(self, title, poll):
        """Build a message that shows the vote count for each option."""
        message = f"{title}\n"
        for number, (option, voters) in enumerate(poll["options"].items(), start=1):
            count = len(voters)
            unit = "vote" if count == 1 else "votes"
            message += f"\n{number}. {option}: {count} {unit}"
        return message

    
    @commands.group(name="vote", invoke_without_command=True)
    async def vote(self, ctx, question: str, number: str):
        """!vote "Question" 1 : Cast your vote"""

        # checks whether the vote already exists, if does not exist, inform user
        if question not in self.votes:
            await ctx.send("This vote does not exist!")
            return

        # checks that the vote is still open, if not open, vote cannot happen
        if not self.votes[question]["is_open"]:
            await ctx.send("This vote has already ended!")
            return

        options = self.votes[question]["options"]
        option_names = list(options.keys())

        # converts the option number into an index, if not a number, inform user
        try:
            index = int(number) - 1
        except ValueError:
            await ctx.send("Please vote with an option number. Example: !vote \"Question\" 1")
            return

        # checks that the number is in range, if not, vote cannot happen
        if not 0 <= index < len(option_names):
            await ctx.send(f"Please choose a number between 1 and {len(option_names)}.")
            return

        option = option_names[index]

        # get user's Discord ID
        user_id = str(ctx.author.id)

        # removes the user's previous vote, if one exists
        for option_votes in options.values():
            if user_id in option_votes:
                option_votes.remove(user_id)

        # adds the user's new vote
        options[option].append(user_id)

        # saves updated vote
        self.save()

        await ctx.send(f"Your vote for {number}. {option} has been recorded!")


    
    @vote.command(name="create")
    async def vote_create(self, ctx, question: str, *options: str):
        """!vote create "Question" "Option1" "Option2" ... : Create a vote"""

        # checks that there are at least 2 vote options, if not, inform user of 2 option requirement
        if len(options) < 2:
            await ctx.send("You need at least 2 options to create a vote!")
            return
        
        # checks that all options are different from each other
        if len(set(options)) != len(options):
            await ctx.send("Options must be different from each other!")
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

        option_lines = "\n".join(f"{number}. {name}" for number, name in enumerate(options, start=1))
        await ctx.send(
            f"Vote created successfully: \n{question}\n{option_lines}\n\n"
            f"Vote with: !vote \"{question}\" 1"
        )


    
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
        result_message = self.build_result_message(f"Results for: {question}", poll)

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
        result_message = self.build_result_message(f"Final results for: {question}", poll)

        # sends final results
        await ctx.send(result_message)


async def setup(bot):
    await bot.add_cog(Vote(bot))