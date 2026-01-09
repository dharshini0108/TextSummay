# ===================================================
# TEXT SUMMARIZATION TOOL
# Developed by: Dharshini S
# Internship: 25 Nov 2025 – 25 Dec 2025
# College: St. Joseph's Institute of Technology
# ===================================================

import re
import math
from collections import Counter, defaultdict

# Minimal stopwords list
STOPWORDS = {
    "a","an","the","and","or","but","if","while","with","of","at","by","for","to","in","on","from",
    "is","are","was","were","be","been","being","that","this","these","those","it","its","as","into",
    "about","over","after","before","between","through","during","per","so","such","no","not","than",
    "too","very","can","could","should","would","will","may","might","must","have","has","had","i",
    "you","he","she","they","we","them","his","her","their","our","us","my","your","what","which",
    "who","whom","whose","when","where","why","how","do","does","did","done","also"
}

def tokenize_words(text):
    return re.findall(r"[A-Za-z']+", text.lower())

def split_sentences(text):
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    return [s.strip() for s in sentences if s.strip()]

def build_word_frequencies(text):
    tokens = tokenize_words(text)
    tokens = [t for t in tokens if t not in STOPWORDS]
    freqs = Counter(tokens)
    max_f = max(freqs.values()) if freqs else 1
    return {k: v / max_f for k, v in freqs.items()}

def score_sentences(sentences, word_freqs):
    scores = defaultdict(float)
    for idx, sent in enumerate(sentences):
        words = tokenize_words(sent)
        if not words:
            continue
        score = sum(word_freqs.get(w, 0) for w in words)
        score /= math.sqrt(len(words))
        scores[idx] = score
    return scores

def summarize(text, ratio=0.3, min_sentences=1):
    sentences = split_sentences(text)
    if len(sentences) <= min_sentences:
        return text

    word_freqs = build_word_frequencies(text)
    sent_scores = score_sentences(sentences, word_freqs)

    k = max(min_sentences, int(len(sentences) * ratio))
    best_idx = sorted(sent_scores, key=sent_scores.get, reverse=True)[:k]
    best_sorted = sorted(best_idx)
    return " ".join(sentences[i] for i in best_sorted)

# ------------------- Demo -------------------
if __name__ == "__main__":
    input_text = input("Enter text to summarize:\n")
    summary = summarize(input_text, ratio=0.35, min_sentences=1)
    print("\n----- SUMMARY -----\n")
    print(summary)
