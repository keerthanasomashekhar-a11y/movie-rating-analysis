let tableData = [];

fetch("http://127.0.0.1:5000/ratings")
    .then(res => res.json())
    .then(data => {
        tableData = data;
        renderTable(data);
        renderChart(data);
    });

function renderTable(data) {
    const tbody = document.querySelector("#ratings-table tbody");
    tbody.innerHTML = "";

    data.forEach(movie => {
        const row = document.createElement("tr");

        row.innerHTML = `
            <td>${movie.movie_id}</td>
            <td>${movie.movie_title}</td>
            <td>${movie.avg_rating.toFixed(2)}</td>
            <td><img src="${getPoster(movie.movie_title)}" width="60"></td>
        `;
        tbody.appendChild(row);
    });
}

// Movie poster using OMDb API
function getPoster(title) {
    return `https://img.omdbapi.com/?t=${encodeURIComponent(title)}&apikey=564727fa`;  
}

// Search function
document.getElementById("search").addEventListener("keyup", () => {
    const value = document.getElementById("search").value.toLowerCase();
    const filtered = tableData.filter(item =>
        item.movie_title.toLowerCase().includes(value)
    );
    renderTable(filtered);
});

// Sorting function
function sortTable(column) {
    const sorted = [...tableData].sort((a, b) => {
        const values = [a.movie_id, b.movie_id, a.movie_title, b.movie_title, a.avg_rating, b.avg_rating];

        if (column === 0) return a.movie_id - b.movie_id;
        if (column === 1) return a.movie_title.localeCompare(b.movie_title);
        if (column === 2) return b.avg_rating - a.avg_rating;
    });

    renderTable(sorted);
}

// Chart.js
function renderChart(data) {
    const labels = data.map(m => m.movie_title);
    const ratings = data.map(m => m.avg_rating);

    new Chart(document.getElementById("ratingChart"), {
        type: "bar",
        data: {
            labels: labels,
            datasets: [{
                label: "Average Rating",
                data: ratings
            }]
        }
    });
}
