import pickle, re, time, csv
import numpy as np
import ollama

with open("data/index.pkl", "rb") as f:
    chunks = pickle.load(f)

# question | accepted answers, separated by ;
tests = """net revenue in FY2025|124,511,744;124,512
gross revenue in FY2025|174,302,064;174,302
gross profit in FY2025|42,684,684;42,685
gross profit margin in FY2025|34.3
operating profit in FY2025|31,284,620;31,285
EBITDA in FY2025|38,222
net profit in FY2025|33,092,162;33,092
earnings per share in FY2025|22.59
cost of sales in FY2024|76,520,370;76,520
total sales volume in FY2025|9,290
export sales volume in FY2025|3,372
local sales market share in FY2025|16.0
dividend income in FY2025|12.7;12,699,882
dividend income from LEPCL in FY2025|6.0
total other income in FY2025|20,465,921;20,466
total assets in FY2025|266,748,030
share capital and reserves in FY2025|175,910,400
finance costs in FY2025|1,370,569
net profit in FY2027|UNKNOWN
DG Khan Cement's gross margin|UNKNOWN"""

def numbers(text):
    return {n.rstrip(".,") for n in re.findall(r"\d[\d,]*\.?\d*", text)}

rows = []
for i, line in enumerate(tests.splitlines(), 1):
    item, expected = line.split("|")
    question = f"What was {item}?"
    start = time.time()
    v = np.array(ollama.embed(model="bge-m3", input=question)["embeddings"][0])
    q = v / np.linalg.norm(v)
    top = sorted(chunks, key=lambda c: -float(q @ c[2]))[:3]
    context = "\n\n".join(f"[PDF page {n}]\n{t}" for n, t, _ in top)
    prompt = ("Answer only from the context, in one short sentence. "
              "Copy numbers exactly as written. Do not convert them. "
              "If it is not there, say you don't know.\n\n"
              f"{context}\n\nQuestion: {question}")
    answer = ollama.generate(model="llama3.2:3b", prompt=prompt,
        options={"temperature": 0, "num_ctx": 4096})["response"].strip()

    if expected == "UNKNOWN":
        correct = bool(re.search(r"know|not (in|mentioned|provided)", answer))
        retrieved = ""
    else:
        wanted = set(expected.split(";"))
        correct = bool(wanted & numbers(answer))
        retrieved = bool(wanted & numbers(context))
    row = [i, question, answer, correct, retrieved, round(time.time() - start)]
    rows.append(row)
    print(row, flush=True)

with open("reports/rag_results.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["No", "Question", "Answer", "Correct", "Retrieved", "Seconds"])
    w.writerows(rows)

print("Correct:", sum(r[3] for r in rows), "of", len(rows))
print("Retrieved:", sum(r[4] is True for r in rows), "of 18")