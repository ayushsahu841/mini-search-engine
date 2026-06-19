import requests
import json

from collections import deque
from urllib.parse import urljoin

from parser import extract_text, extract_links


start_url = "https://quotes.toscrape.com"

queue = deque([start_url])

visited = set()

pages = []

MAX_PAGES = 20


while queue and len(visited) < MAX_PAGES:

    url = queue.popleft()

    if url in visited:
        continue

    print("Visiting:", url)

    visited.add(url)

    try:
        response = requests.get(url)

        html = response.text

        text = extract_text(html)

        pages.append({
            "url": url,
            "text": text
        })

        links = extract_links(html)

        for link in links:

            absolute_url = urljoin(url, link)

            if absolute_url not in visited:
                queue.append(absolute_url)

    except Exception as e:
        print("Error:", e)


with open("data/pages.json", "w") as f:
    json.dump(pages, f, indent=4)

print("\nSaved", len(pages), "pages")