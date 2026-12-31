"""Text-mining pipeline for Chinese social media comments.

Steps: clean -> segment (jieba + custom dictionary) -> remove stopwords
       -> word / n-gram counts -> rule-based topic shares

Usage (from the repo root):
    python src/text_mining.py
    python src/text_mining.py --input my_comments.csv --column comment
"""
import argparse
import json
import re
from collections import Counter
from pathlib import Path

import jieba
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DICT_DIR = ROOT / "dictionaries"


def clean(text):
    """Drop @mentions, HTML tags, emoji and punctuation; keep decimals like 9.9."""
    text = re.sub(r"@\S+", " ", str(text))
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"(?<!\d)\.|\.(?!\d)", " ", text)
    text = re.sub(r"[^\u4e00-\u9fa5A-Za-z0-9.]+", " ", text)
    return text.strip().lower()


def segment(text, stopwords):
    """jieba precise mode, then stopword filtering."""
    words = (w.strip() for w in jieba.cut(text, cut_all=False))
    return [w for w in words if w and w not in stopwords]


def ngrams(token_lists, n):
    """Count n-grams inside each comment, never across two comments."""
    counts = Counter()
    for tokens in token_lists:
        counts.update(" ".join(tokens[i:i + n]) for i in range(len(tokens) - n + 1))
    return counts


def topic_shares(word_counts, topics):
    """Sum keyword mentions per topic and convert them to shares."""
    table = pd.DataFrame(
        {"mentions": {t: sum(word_counts[k] for k in kws) for t, kws in topics.items()}}
    )
    total = table["mentions"].sum()
    table["share"] = (table["mentions"] / total).round(3) if total else 0.0
    return table.sort_values("mentions", ascending=False)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default=ROOT / "data" / "sample_comments.csv")
    parser.add_argument("--column", default="comment")
    parser.add_argument("--output", default=ROOT / "output")
    args = parser.parse_args()

    jieba.setLogLevel(20)
    jieba.load_userdict(str(DICT_DIR / "custom_dict.txt"))
    stopwords = set((DICT_DIR / "stopwords.txt").read_text(encoding="utf-8").split())
    topics = json.loads((DICT_DIR / "topic_keywords.json").read_text(encoding="utf-8"))

    comments = pd.read_csv(args.input)[args.column].dropna().map(clean)
    tokens = [segment(c, stopwords) for c in comments if c]

    out = Path(args.output)
    out.mkdir(parents=True, exist_ok=True)
    counts = {n: ngrams(tokens, n) for n in (1, 2, 3)}
    for n, counter in counts.items():
        pd.DataFrame(counter.most_common(50), columns=["term", "count"]).to_csv(
            out / f"top_{n}gram.csv", index=False, encoding="utf-8-sig")

    shares = topic_shares(counts[1], topics)
    shares.to_csv(out / "topic_shares.csv", index_label="topic")
    shares["share"].sort_values().plot.barh(color="#2a9d8f", figsize=(7, 3))
    plt.xlabel("Share of keyword mentions")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig(out / "topic_shares.png", dpi=150)

    print(f"{len(tokens)} comments processed\n")
    print(shares.to_string())
    print("\nTop bigrams:", counts[2].most_common(5))


if __name__ == "__main__":
    main()
