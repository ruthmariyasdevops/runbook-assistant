import glob
import re
import sys

question = " ".join(sys.argv[1:]).lower()
words = set(re.findall(r"\w+", question))

for name in glob.glob("runbooks/*.md"):
    with open(name, encoding="utf-8") as file:
        text = file.read().lower()
    score = len(words & set(re.findall(r"\w+", text)))
    print(score, name)