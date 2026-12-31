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

question = " ".join(sys.argv[1:])
question_numbers = embed(question)

best_score, best_name, best_text = 0, "", ""
for name in glob.glob("runbooks/*.md"):
    with open(name, encoding="utf-8") as file:
        text = file.read()
    score = similarity(question_numbers, embed(text))
    if score > best_score:
        best_score, best_name, best_text = score, name, text

if best_score < 0.55:
    sys.exit(f"Not found in runbooks (best score {best_score:.3f})")

prompt = f"Answer using only this runbook, and include all its relevant steps and commands. If it does not answer the question, say 'not found'.\n\nRunbook:\n{best_text}\nQuestion: {question}"
answer = client.interactions.create(model="gemini-3.5-flash-lite", input=prompt)
print(answer.output_text)
print(f"\nSource: {best_name} (score {best_score:.3f})")