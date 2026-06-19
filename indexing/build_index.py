import json
import os

from preprocess import preprocess

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

pages_file = os.path.join(BASE_DIR, "data", "pages.json")

with open(pages_file) as f:
    pages = json.load(f)

documents = []

for page in pages:

    tokens = preprocess(page["text"])

    documents.append({
        "url": page["url"],
        "tokens": tokens
    })


inverted_index = {}

for doc_id, doc in enumerate(documents):

    for token in doc["tokens"]:

        if token not in inverted_index:
            inverted_index[token] = []

        if doc_id not in inverted_index[token]:
            inverted_index[token].append(doc_id)


print(inverted_index["life"])

output_file = os.path.join(
    BASE_DIR,
    "data",
    "index.json"
)

with open(output_file, "w") as f:
    json.dump(inverted_index, f, indent=4)

print("Saved index")