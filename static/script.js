// Elements
const searchInput = document.getElementById("searchInput");
const searchBtn = document.getElementById("searchBtn");
const resultsDiv = document.getElementById("results");
const suggestionsDiv = document.getElementById("suggestions");

// Search button
searchBtn.addEventListener("click", async () => {

    const query = searchInput.value;

    const response = await fetch(`/search?q=${query}`);
    const data = await response.json();

    resultsDiv.innerHTML = "";
    suggestionsDiv.innerHTML = "";

    for (const result of data.results) {

        resultsDiv.innerHTML += `
        <div class="card">

            <div class="score">
                Relevance Score : ${result.score}
            </div>

            <div class="site">
                ${new URL(result.url).hostname}
            </div>

            <a class="link" href="${result.url}" target="_blank">
                ${result.title}
            </a>

            <div class="snippet">
                ${result.snippet}
            </div>

            <div class="url">
                ${result.url}
            </div>

        </div>
        `;
    }

});

// Autocomplete
searchInput.addEventListener("input", async () => {

    const prefix = searchInput.value;

    if (prefix === "") {
        suggestionsDiv.innerHTML = "";
        return;
    }

    const response = await fetch(
        `/autocomplete?prefix=${prefix}`
    );

    const suggestions = await response.json();

    suggestionsDiv.innerHTML = "";

    for (const word of suggestions) {

        suggestionsDiv.innerHTML += `
        <div class="suggestion">
            ${word}
        </div>
        `;
    }

    document.querySelectorAll(".suggestion").forEach(item => {

        item.addEventListener("click", () => {

            searchInput.value = item.innerText;
            suggestionsDiv.innerHTML = "";
            searchBtn.click();

        });

    });

});

// Search on Enter
searchInput.addEventListener("keydown", (e) => {

    if (e.key === "Enter") {
        searchBtn.click();
    }

});