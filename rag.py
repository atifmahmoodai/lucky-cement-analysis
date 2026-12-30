import os, pickle
import numpy as np
import pdfplumber, ollama

def embed(text):
    v = np.array(ollama.embed(model="bge-m3", input=text)["embeddings"][0])
    return v / np.linalg.norm(v)

if not os.path.exists("data/index.pkl"):
    chunks = []
    with pdfplumber.open("data/lucky_annual.pdf") as pdf:
        for n in range(143, 284):  # analysis and unconsolidated accounts
            text = pdf.pages[n - 1].extract_text() or ""
            for i in range(0, len(text), 1300):
                part = text[i:i + 1500]
                chunks.append((n, part, embed(part)))
            print("Indexed page", n)
    with open("data/index.pkl", "wb") as f:
        pickle.dump(chunks, f)

with open("data/index.pkl", "rb") as f:
    chunks = pickle.load(f)

import re

while question := input("\nQuestion (Enter to quit): "):
    q = embed(question)
    top = sorted(chunks, key=lambda c: -float(q @ c[2]))[:3]
    context = "\n\n".join(f"[PDF page {n}]\n{t}" for n, t, _ in top)
    prompt = ("Answer only from the context, in one short sentence. "
              "Copy numbers exactly as written. Do not convert them. "
              "If it is not there, say you don't know.\n\n"
              f"{context}\n\nQuestion: {question}")
    answer = ollama.generate(model="llama3.2:3b", prompt=prompt,
                             options={"temperature": 0, "num_ctx": 4096})["response"]
    print(answer)
    for number in re.findall(r"\d[\d,]*\.?\d*", answer):
        pages = [n for n, t, _ in top if number.rstrip(".,") in t]
        print(f"  {number}: found on pages {pages}" if pages
              else f"  {number}: NOT FOUND, do not trust")
    print("Note: statement tables are usually in PKR thousands.")