# Experimental ranking method.
# Final API uses search_engine.py.

import os
import json

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

index_file = os.path.join(BASE_DIR, "data", "index.json")
pages_file = os.path.join(BASE_DIR, "data", "pages.json")

with open(index_file) as f:
    inverted_index = json.load(f)

with open(pages_file) as f:
    pages = json.load(f)


query = input("Search: ").lower()

words = query.split()

result_set = None

for word in words:

    if word not in inverted_index:
        result_set = set()
        break

    current_docs = set(inverted_index[word])

    if result_set is None:
        result_set = current_docs

    else:
        result_set = result_set.intersection(current_docs)


if result_set:

    print("\nResults:\n")

    for doc_id in result_set:
        print(pages[doc_id]["url"])

else:
    print("No results found.")