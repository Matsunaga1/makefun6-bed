# The blanket's closing argument.
from os import makedirs

plea = (
    "Stay. Outside this blanket it's 6 a.m., your inbox has 47 opinions, "
    "and I warmed this exact spot for eight hours - leaving now would be "
    "a betrayal of thermodynamics."
)

makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as out:
    out.write(plea + "\n")
