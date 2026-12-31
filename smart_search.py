import glob
import math
import sys
from google import genai

client = genai.Client()

def embed(text):
    result = client.models.embed_content(model="gemini-embedding-001", contents=text)
    return result.embeddings[0].values

def similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (math.hypot(*a) * math.hypot(*b))

question = embed(" ".join(sys.argv[1:]))

for name in glob.glob("runbooks/*.md"):
    with open(name, encoding="utf-8") as file:
        score = similarity(question, embed(file.read()))
    print(round(score, 3), name)