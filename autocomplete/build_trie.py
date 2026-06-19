import json
import os
from autocomplete.trie import Trie

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
index_file = os.path.join(BASE_DIR, "data", "index.json")

with open(index_file) as f:
    inverted_index = json.load(f)

trie = Trie()

for word in inverted_index:
    trie.insert(word)

print("Trie built")

while True:
    prefix = input("Prefix: ").lower()

    if prefix == "exit":
        break

    print(trie.search_prefix(prefix))