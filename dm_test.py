# coding:utf-8
from src.dialogue_management import DM
import time

current_timestamp = int(time.time() * 1000)
dm = DM()
session_id = str(current_timestamp)
print("###流程开始###")
history = []
flag, if_end, resp = dm.start(session_id, "unidt_meeting_room_new", user_id="xiatian84", user_name="夏天")
print("Bot:")
for i in resp:
    print(i, end="", flush=True)
print()
while True:
    user_query = input("User:")
    t0 = time.time()
    flag, if_end, resp = dm.reply(session_id, user_query)
    for idx, i in enumerate(resp):
        if idx == 0:
            print(f"^^^^^^等待时间为{time.time() - t0}^^^^^^^")
        print(i, end="", flush=True)
    print()
    if if_end:
        break
print("###流程结束###")

"""
history = [
{"bot": "xxxxx"},
{"user": "xxxxx"},
{"bot": "nnnnn"}
]
"""
