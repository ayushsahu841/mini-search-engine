import re

STOPWORDS = {
    "the", "a", "an", "is", "are", "of", "in",
    "to", "and", "on", "for", "with", "that",
    "this", "it", "as", "by", "at", "be"
}

def preprocess(text):

    text = text.lower()

    words = re.findall(r'\b[a-z]+\b', text)

    tokens = []

    for word in words:
        if word not in STOPWORDS:
            tokens.append(word)

    return tokens