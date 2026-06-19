# 🔍 Mini Search Engine

A lightweight search engine built from scratch using **Python** and **FastAPI**. The project crawls webpages, builds an inverted index, ranks documents using **TF-IDF**, and provides a modern web interface with **Trie-based autocomplete**.

---

## ✨ Features

- 🌐 Web crawling and page parsing
- 📝 Text preprocessing and tokenization
- 📚 Inverted index construction
- 📈 TF-IDF-based document ranking
- ⚡ Top-k retrieval of relevant documents
- 🔎 Trie-based autocomplete suggestions
- 🚀 FastAPI backend
- 🎨 Interactive frontend with search results and snippets
- ⌨️ Enter key support for search

---

## 🛠 Tech Stack

- **Backend:** Python, FastAPI
- **Frontend:** HTML, CSS, JavaScript
- **Algorithms:** Inverted Index, TF-IDF, Trie
- **Libraries:** BeautifulSoup, Requests

---

## 📂 Project Structure

```text
mini-search-engine/
│
├── api/             # FastAPI endpoints
├── autocomplete/    # Trie implementation
├── crawler/         # Web crawler and parser
├── data/            # Crawled pages and inverted index
├── experiments/     # Experimental ranking methods
├── indexing/        # Preprocessing and index construction
├── ranking/         # Search engine logic
├── static/          # CSS and JavaScript
├── templates/       # HTML templates
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone <repo-url>
cd mini-search-engine
```

Create and activate a virtual environment:

```bash
python -m venv venv

# macOS/Linux
source venv/bin/activate

# Windows
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the server:

```bash
uvicorn api.main:app --reload
```

Open:

```
http://127.0.0.1:8000
```

---

## 🏗 Architecture

```text
Crawler
   ↓
Pages
   ↓
Preprocessing
   ↓
Inverted Index
   ↓
TF-IDF Ranking
   ↓
FastAPI Backend
   ↓
Frontend UI
```

---

## 🚀 Future Improvements

- PageRank integration
- BM25 ranking
- Semantic search with embeddings
- Query highlighting
- Support for larger datasets

---

## 📸 Screenshots

### Homepage

<img src="assets/homepage.png" width="800">

### Autocomplete

<img src="assets/autocomplete.png" width="800">

### Search Results

<img src="assets/result.png" width="800">

---

## 📜 License

This project is intended for educational purposes.