import discord
from discord.ext import commands, tasks
import logging
from dotenv import load_dotenv
import os, requests, json
import datetime as dt
from zoneinfo import ZoneInfo

load_dotenv()
token = os.getenv('DISCORD_TOKEN')

handler = logging.FileHandler('discord.log', 'w', 'utf-8')
intents = discord.Intents.default()
intents.message_content = True
intents.members = True
# REMEMBER TO SPELL AC AS AC NOT ANY OTHER WAY (ok im ass at doing that we changing it to AC)
AC = None

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    if not countdown.is_running():
        countdown.start()
    print(f"im bak awake wsg, ma naems {bot.user.name}")

@bot.event
async def on_member_join(member):
    await member.send(f"Welcome {member.name} !!!")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if "shit" in message.content.lower():
        await message.delete()
        await message.channel.send(f"{message.author.mention} DONT FREAKING SAY THAT DUDE NOT COOL")

    await bot.process_commands(message)
#update this so it works w the triggger/responses of responses.json

# !hello
# tutorial command thingy
@bot.command()
async def hello(ctx):
    await ctx.send(f"hey {ctx.author.mention}!")

# slight notes here oki
# so async def <command name>()
# then the parameters you put ^ inside
# are the order it parses the message
# so ctx gets the context of the message (location and stuff)
# then you can assign variables to the rest of it
# adding * parses the rest of the message as the following variable 
# thas why below the message is everything after the ctx

@bot.command()
async def echo(ctx, *, message):
    await ctx.message.delete()
    await ctx.send(f"{message}")

# @bot.command()
# async def purge(ctx, rmvdNum):
# add so you need admin perms to this and echo cmd

@bot.command()
async def poll(ctx, *, message):
    await ctx.message.delete()
    ops = [opt.strip() for opt in message.split(",")]
    opNum = len(ops)
    if opNum > 10:
        await ctx.send("Too many options, gotta be below 10 srry")
        return

    emojis = ["1️⃣", "2️⃣", "3️⃣", "4️⃣", "5️⃣", "6️⃣", "7️⃣", "8️⃣", "9️⃣", "🔟"]
    pollMsg = ("@everyone Poll!!!\n Pick one pls:\n")

    for i in range(opNum):
#       if len(pollMsg) > 83:
# update this for like nice formatting idk how to config it yet
        pollMsg += (f"\t{emojis[i]} {ops[i]}")
        pollMsg += ("\n")
    poll = await ctx.send(pollMsg)

    for i in range(opNum):
        await poll.add_reaction(emojis[i])

# @bot.command()
# async def checkServer(ctx):

# lwk js pings servers in the servers.json and returns the response as a embed (mainly for mc servers but testing w my server rn)

# adds a new countdown, sends a message if no announcements channel has been set yet
@bot.command()
async def addCountdown(ctx, days: int, *, name):
    if AC is None:
           await ctx.send("SET AN ANNOUNCEMENT CHANNEL WITH !setAnnounce FIRST!!!")
           return
    else:
        with open("ctdowns.json", "r", encoding="utf-8") as file:
                data = json.load(file)
        data.append({
            "Days" : days,
            "Name" : name
            })
        with open("ctdowns.json", "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4)
        await ctx.send(f"Countdown \"{name}\" added!")


# what actually sends the ctdowns at like... 9 am every day, mabye 8 am idk (set to every 24 hours after bot startup) (this also handles countdown deletion when days == 0)
# OK FINISH THIS TO USE AS GOOBY IN BETA ON WAFFL ASAP (DONEEE)
# Perhaps update the hour =9 to a variable so I can edit this faster (I dont like scrolling with nano I should config that text editor)
@tasks.loop(time=dt.time(hour=9, tzinfo=ZoneInfo("America/Los_Angeles")))
async def countdown():
    with open("ctdowns.json", "r", encoding="utf-8") as file:
        data = json.load(file)
    for i in range(len(data)):
        if(data[i]["Days"] == 0):
            await AC.send(f"{data[i]["Name"]} TODAY!!!!")
            del data[i]
        else:
            await AC.send(f"{data[i]["Days"]} days till {data[i]["Name"]}")
        with open("ctdowns.json", "w", encoding="utf-8") as f:
                    json.dump(data, f, indent=4)

# Updates countdown days remaining at 1 AM (days -= 1)
@tasks.loop(time=dt.time(hour=1, tzinfo=ZoneInfo("America/Los_Angeles")))
async def count():
    with open("ctdowns.json", "r", encoding="utf-8") as file:
            data = json.load(file)
    for i in range(len(data)):
         data[i]["Days"] -= 1
    with open("ctdowns.json", "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)
    
#gtest parsing + addition
@bot.command()
async def count(ctx):
    with open("ctdowns.json", "r", encoding="utf-8") as file:
        data = json.load(file)
    for i in range(len(data)):
        if(data[i]["Days"] == 0):
            await AC.send(f"{data[i]["Name"]} TODAY!!!!")
            del data[i]
        else:
            await AC.send(f"{data[i]["Days"]} days till {data[i]["Name"]}")
            data[i]["Days"] -= 1

    #saves updated -= 1 to ctdown
    with open("ctdowns.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

# purely to test the announcements channel setting
@bot.command()
async def testAnnounce(ctx):
    if AC is not None:
        await AC.send("HIII")
    else:
        await ctx.send("NOT SET, Set with !setAnnounce")

@bot.command()
async def setAnnounce(ctx):
    global AC
    AC = ctx.channel
    await ctx.send(f"Announcement channel set to #{AC}")

bot.run(token, log_handler=handler, log_level=logging.DEBUG)
