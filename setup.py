from config import Config

print("Setup for HackatimeProgressBar")
print("Please Enter your hackatime API Key:")
api_key = input()
print("Please enter the user id (username) of the person you want to track. eg. 'jan' ")
user_id = input()

print("what's your goal?")
goal = input()

print("How many hours per day is said goal?")
hours_per_day = input()

positions = ["left-bottom", "right-bottom", "top-left", "top-right", "bottom-left", "bottom-right", "bottom-center", "top-center"]


print("where do you want the widget?")
for position in positions:
    i = positions.index(position)
    print(f"{i+1}. {position}")
widget = input(f"[1-{len(positions)}]: ")

position = positions.index(widget)

print("should HackatimeProgressBar add itself to the autostart?")
autostart = input("y/n: ")
if autostart == "y":
    autostart = True
else:
    autostart = False

cfg = Config()
cfg.set("hackatime_token", api_key)
cfg.set("username", user_id)
cfg.set("goal", goal)
cfg.set("hours_per_day", hours_per_day)
cfg.set("location", position)
cfg.set("autostart", autostart)