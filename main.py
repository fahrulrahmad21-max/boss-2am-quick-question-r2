import os

PARTS = [
    "Next time you ping ",
    "'quick question' at 2 a.m., ",
    "I'm replying with my resignation ",
    "and a calendar invite titled ",
    "'Per my last dream.'",
]

text = "".join(PARTS)
try:
    os.makedirs("/output", exist_ok=True)
except OSError:
    pass
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text)
