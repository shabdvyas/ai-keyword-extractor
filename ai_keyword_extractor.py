"""AI Keyword Extractor — TF-IDF keyword extraction from scratch. Stdlib only."""
import argparse, math, re
from collections import Counter

STOPWORDS = set("""a an the and or but if then else for of to in on at by with from as is are was were be been
being have has had do does did will would shall should can could may might must i you he she it we they
this that these those am an""".split())

def tokenize(text):
    return [w for w in re.findall(r"[a-z]+", text.lower()) if w not in STOPWORDS and len(w) > 2]

def extract(text, top_n=8):
    # Treat each sentence as a document so IDF is meaningful on a single text.
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    docs = [tokenize(s) for s in sentences] or [tokenize(text)]
    df = Counter()
    for d in docs:
        for w in set(d):
            df[w] += 1
    n_docs = len(docs)
    all_tokens = [w for d in docs for w in d]
    tf = Counter(all_tokens)
    scores = {}
    for w, count in tf.items():
        idf = math.log((n_docs + 1) / (df[w] + 1)) + 1
        scores[w] = round(count * idf, 3)
    return sorted(scores.items(), key=lambda kv: -kv[1])[:top_n]

def main():
    p = argparse.ArgumentParser(description="AI Keyword Extractor (TF-IDF)")
    p.add_argument("--text", default="Machine learning models learn patterns from data. Data science uses machine learning to find patterns and make predictions from large datasets.")
    p.add_argument("--top", type=int, default=8)
    args = p.parse_args()
    print("AI Keyword Extractor (TF-IDF)")
    for word, score in extract(args.text, args.top):
        print(f"  {word}: {score}")

if __name__ == "__main__":
    main()
