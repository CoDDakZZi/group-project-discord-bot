# Group Project Management Discord Bot

A Discord bot that helps teams manage their projects effectively.

- **Target Users:** Students and small teams working on group projects who communicate through Discord
- **Goal:** To help teams manage their projects effectively and keep group work running smoothly

---

## Features

| Feature | Description |
|---|---|
| 🗳️ **Vote** | Create votes, vote by option number, check results, and end votes |
| ✅ **To-Do List** | Manage each member's tasks, assign tasks to others, and mark them as complete |
| 👥 **Role** | Assign and view each member's roles in the team |
| 📅 **Schedule** | Manage deadlines with D-Day and receive automatic reminders |
| 📢 **Announcement** | Post, view, and delete team announcements |
| ❓ **Help** | Show all available commands |

All data is saved in JSON files, so it remains even after the bot restarts.

---

## Commands

### Basic
| Command | Description |
|---|---|
| `!help` | Show all commands |

### Vote
| Command | Description |
|---|---|
| `!vote create "Question" "Option1" "Option2" ...` | Create a vote (at least 2 different options) |
| `!vote "Question" 1` | Cast your vote by option number |
| `!vote result "Question"` | Show the results of a vote |
| `!vote end "Question"` | End a vote and show the final results |

- Each member has only one vote per question. If you vote again, your previous vote is moved to the new option.
- Option numbers are shown when a vote is created and in the results.

### To-Do List
| Command | Description |
|---|---|
| `!todo` | Show my to-do list |
| `!todo @member` | Show a member's to-do list |
| `!todo all` | Show every member's to-do list |
| `!todo add "Task"` | Add a task to my to-do list |
| `!todo add @member "Task"` | Add a task to a member's to-do list |
| `!todo done 1` | Mark task #1 in my list as complete |
| `!todo done 1,2,3` | Mark multiple tasks in my list as complete |
| `!todo done @member 1` | Mark task #1 in a member's list as complete |
| `!todo done @member 1,2,3` | Mark multiple tasks in a member's list as complete |
| `!todo delete 1` | Delete task #1 from my list |
| `!todo delete 1,2,3` | Delete multiple tasks from my list |
| `!todo delete @member 1` | Delete task #1 from a member's list |
| `!todo delete @member 1,2,3` | Delete multiple tasks from a member's list |

- Task numbers are shown in the to-do list.

### Role
| Command | Description |
|---|---|
| `!role` | Show every member's roles |
| `!role @member` | Show a member's roles |
| `!role add "Role"` | Add a role to myself |
| `!role add @member "Role"` | Assign a role to a member |
| `!role delete "Role"` | Remove a role from myself |
| `!role delete @member "Role"` | Remove a role from a member |

- Role names are not case-sensitive (e.g., `developer 1` and `Developer 1` are the same role).

### Schedule
| Command | Description |
|---|---|
| `!schedule` | Show all schedules with D-Day (closest date first) |
| `!schedule "Schedule"` | Show a specific schedule with D-Day |
| `!schedule add "Schedule" YYYY-MM-DD` | Add a schedule |
| `!schedule delete "Schedule"` | Delete a schedule |

- **Automatic reminder:** The bot mentions `@everyone` one day before (D-1) and on the day (D-Day) of each schedule, in the channel where the schedule was added.

### Announcement
| Command | Description |
|---|---|
| `!announcement` | Show all announcements |
| `!announcement add "Message"` | Post an announcement |
| `!announcement delete 1` | Delete an announcement by its number |

### Usage Tip
If a question, option, task, role, or schedule name contains spaces, wrap it in double quotes.

```
✅ !vote create "Which topic?" "Discord bot" "Web game"
❌ !vote create Which topic? Discord bot Web game
```

---

## Project Structure

```
group-project-discord-bot/
├── cogs/
│   ├── announcement.py   # Announcement commands
│   ├── role.py           # Role commands
│   ├── schedule.py       # Schedule commands and automatic reminders
│   ├── todo.py           # To-do list commands
│   └── vote.py           # Vote commands
├── main.py               # Starts the bot, loads all modules, handles common errors
├── storage.py            # Shared functions for loading and saving JSON data
├── requirements.txt      # Required libraries
├── .env.example          # Example of the .env file
└── README.md
```

- Each feature is a separate module (**Cog**) in the `cogs` folder, and `main.py` loads them when the bot starts.
- If one module has an error, the other modules still work.

### Data Storage
Data is saved as JSON files in the `data/` folder, which is created automatically when the bot runs.

| File | Contents |
|---|---|
| `data/vote.json` | Votes, options, and the IDs of members who voted for each option |
| `data/todo.json` | Each member's tasks and whether they are complete |
| `data/role.json` | Each member's roles |
| `data/schedule.json` | Schedules, dates, reminder channels, and reminder status |
| `data/announcement.json` | Announcements, authors, and posting times |

Members are stored by their Discord user ID, not by name, because names can change.

---

## Requirements

- Python 3.10 or higher
- [discord.py](https://github.com/Rapptz/discord.py)
- [python-dotenv](https://github.com/theskumar/python-dotenv)

---

## Installation

### 1. Clone the repository
```
git clone https://github.com/CoDDakZZi/group-project-discord-bot.git
cd group-project-discord-bot
```

### 2. Install the libraries
```
pip install -r requirements.txt
```

### 3. Create a Discord bot
1. Go to the [Discord Developer Portal](https://discord.com/developers/applications) and click **New Application**.
2. In the **Bot** tab, click **Reset Token** and copy the token.
3. In the same tab, turn on **Server Members Intent** and **Message Content Intent**, then click **Save Changes**.
4. Go to **OAuth2 → URL Generator**.
   - **Scopes:** `bot`
   - **Bot Permissions:** View Channels, Send Messages, Read Message History, Embed Links, Mention Everyone
5. Open the generated URL in your browser and invite the bot to your server.

### 4. Set the bot token
Copy `.env.example`, rename the copy to `.env`, and paste your bot token:
```
DISCORD_TOKEN=your_bot_token_here
```
> ⚠️ Never share your token or upload the `.env` file. It is already excluded by `.gitignore`.

---

## Running the Bot

```
python main.py
```

If it starts successfully, you will see:
```
Loaded: cogs.vote
Loaded: cogs.todo
Loaded: cogs.role
Loaded: cogs.schedule
Loaded: cogs.announcement
Logged in as YourBotName
```

Type `!help` in your Discord server to see all commands.
To stop the bot, press **Ctrl + C** in the terminal.

---

## Team Members

| Role | Name | Files |
|---|---|---|
| Developer 1 | Sunwoo Cheon | `main.py`, `storage.py`, `cogs/announcement.py`, `cogs/schedule.py` |
| Developer 2 | CHIA JOEL XUANSI | `cogs/vote.py` |
| Developer 3 | ARTURO RAMOS MIRANDA | `cogs/todo.py` |
| Developer 4 | SAEED ALI SAEED HELAL ALKAABI | `cogs/role.py` |

---

## References

- [discord.py Documentation](https://discordpy.readthedocs.io/)
- [python-dotenv](https://github.com/theskumar/python-dotenv)
- [Discord Developer Portal](https://discord.com/developers/docs/intro)