import json
import os
import math
from collections import Counter
from indexing.preprocess import preprocess

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pages_file = os.path.join(BASE_DIR, "data", "pages.json")
index_file = os.path.join(BASE_DIR, "data", "index.json")

with open(pages_file) as f:
    pages = json.load(f)

with open(index_file) as f:
    inverted_index = json.load(f)

N = len(pages)

def search(query):
    # Process query
    query_words = preprocess(query)

    result_set = None

    # Boolean retrieval
    for word in query_words:
        if word not in inverted_index:
            return []

        current_docs = set(inverted_index[word])

        if result_set is None:
            result_set = current_docs
        else:
            result_set = result_set.intersection(current_docs)

    scores = []

    # Compute TF-IDF scores
    for doc_id in result_set:
        page = pages[doc_id]
        tokens = preprocess(page["text"])
        freq = Counter(tokens)

        score = 0

        for word in query_words:
            tf = freq[word]
            df = len(inverted_index[word])
            idf = math.log(N / df)
            score += tf * idf

        scores.append({
            "score": round(score, 2),
            "url": page["url"],
            "snippet": page["text"][:180]
        })

    # Return top 5 results
    return sorted(
        scores,
        key=lambda x: x["score"],
        reverse=True
    )[:5]