import glob
import math
import os
from google import genai

client = genai.Client()

def embed(text):
    result = client.models.embed_content(model="gemini-embedding-001", contents=text)
    return result.embeddings[0].values

def similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (math.hypot(*a) * math.hypot(*b))

books = {}
for name in glob.glob("runbooks/*.md"):
    with open(name, encoding="utf-8") as file:
        books[os.path.basename(name)] = embed(file.read())

tests = [
    ("my drive has no free room", "disk.md"),
    ("another app is already on 8080", "port.md"),
    ("my script will not run, access denied", "permission.md"),
    ("how to book a train ticket", None),
    ("my database is very slow", None),
    ("server is not working", None),
]

passed = 0
for question, expected in tests:
    numbers = embed(question)
    score, name = max((similarity(numbers, value), key) for key, value in books.items())
    got = name if score >= 0.55 else None
    passed += got == expected
    print("PASS" if got == expected else "FAIL", f"{score:.3f}", question, "->", got)

print(f"{passed} of {len(tests)} passed")