from bs4 import BeautifulSoup


def extract_text(html):
    soup = BeautifulSoup(html, "html.parser")

    return soup.get_text(separator=" ", strip=True)


def extract_links(html):
    soup = BeautifulSoup(html, "html.parser")

    links = []

    for a in soup.find_all("a"):
        href = a.get("href")

        if href:
            links.append(href)

    return links