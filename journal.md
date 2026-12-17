## 11/27/2026
### ~2 hrs
Ok so today I lwk js followed the start of a tutorial for making discord bots and then stoped following it like half way through bcuz I wanted to make other things, super strange how loose python is cuz im so used to how strict java is but its kindaaaa nice but also somewhat confusing cuz it seems like I shouldent be able to do so much of what I can do
Set up a buncha basic config and a couple of commands, got a doc of ideas of other features I got saved so ima be adding those later on but for now we have message detection (which I wanna update for message reactions from the stuff in the responses.json) for like cool reactions and stuff (somewhat stealing from mimu in my server right now)
Anyways main focus of today was editing the poll command I kept updating it to have a nicer format and other stuff, made it auto detect the amount of poll choices based on the command sent insted of having to send the amount first. But I think ima keep working on it more later as its getting late and im pretty tired. (one big change I wanna make is switching from not / commands to / commands)

## 11/30/2026 - 12/1/2026
### ~2hr
Ok so set up the announcement channel correctly so that bot will know where to send messages for announcements. I figured out how to use requests for python since I wanna eventually add a command that displays if a mc server is online along with other details for people to see, server isnt online atm so im not implementing the feature yet. 
Also worked on countdown feature for like countdowns to events and such (Wanna make this for upcoming Sea of Sorrow (silksong)) but I had to figure out how to use .json files for that so I spent some time figuring that out and eventaully got a working countdown!!! Anyways I find it interesting how .json files are treated as an array of arrays 
when parsed but its really nice how its formatted and really easy to use. Also had to figure out how to make this countdown run every day at a specific time so I had to add another library for that but it should work.

## 12/6/2026
### ~1hr
Finally deploying goooby so I can use it on ma server for countdowns to Sea Of Sorrow (siksong!!) but I somehow diddnt realize im horrible at spelling and had two announcement channel variables (one had a typo the other diddnt) because somehow everything worked up to this point, I thought I had fixed it when I renamed the one typo occurene but 
there was a LOT more I had to fix (tysm vscode for find and replace) but im so bad at spelling it right im just renaming announcement channel to AC so I dont mess up with spelling anymore. Anyways since its deployed and running for my personal sever I made a new discord bot on the discord dev portal so I can run it locally for development and 
have it working for my server at the same time.

## 12/10/2026
### ~30 min
Updated the countdown event to not update the days remaining at 9 when the bot sends a message but rather at 1 am in the morning so people can set countdowns the day of an event but after the bot sent the message so that the days stays correct, people kept getting confused and setting stuff wrong lol. Also caught up on a bit of journaling I missed
(Only partially finished the last two so I just polished them up) and my date format isnt consistant so from now on ill be using m/d/y.

## 12/17/2026
### 
So Goooby isnt sending the daily countdown messages on my server so im tryin to figure out why and what I gotta update... I think i js messed up the code im confused my updates are kinda weird atm. I think ima setup a branch for this test code and the code running on my servers goooby so i can know whats going on, something got broken idk what.
Uh ok i was trying to push to git but i kept forgetting to do git commit lmao, still figuring out branches w the cli and I forgot basic stuff now :<