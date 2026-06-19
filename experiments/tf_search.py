# Experimental ranking method.
# Final API uses search_engine.py.

import json
import os
from collections import Counter
from indexing.preprocess import preprocess

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pages_file = os.path.join(BASE_DIR, "data", "pages.json")

with open(pages_file) as f:
    pages = json.load(f)

query = input("Search: ").lower()
query_words = query.split()
scores = []

for page in pages:
    tokens = preprocess(page["text"])
    freq = Counter(tokens)

    score = 0
    for word in query_words:
        score += freq[word]

    scores.append((score, page["url"]))

scores.sort(reverse=True)

for score, url in scores[:5]:
    if score > 0:
        print(score, url)