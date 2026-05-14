document.addEventListener('DOMContentLoaded', () => {
    const searchInput = document.getElementById('movie-search');
    const searchBtn = document.getElementById('search-btn');
    const suggestionsBox = document.getElementById('suggestions');
    const resultsSection = document.getElementById('results-section');
    const grid = document.getElementById('recommendations-grid');
    const loading = document.getElementById('loading');
    const errorMsg = document.getElementById('error-message');

    let allMovies = [];

    // Fetch movie list for autocomplete
    fetch('/api/movies')
        .then(res => res.json())
        .then(data => {
            allMovies = data;
        })
        .catch(err => console.error("Error fetching movies list:", err));

    // Handle typing in search bar for suggestions
    searchInput.addEventListener('input', () => {
        const query = searchInput.value.toLowerCase();
        suggestionsBox.innerHTML = '';
        
        if (query.length < 2) {
            suggestionsBox.classList.add('hidden');
            return;
        }

        const filtered = allMovies.filter(movie => movie.toLowerCase().includes(query)).slice(0, 5);
        
        if (filtered.length > 0) {
            filtered.forEach(movie => {
                const div = document.createElement('div');
                div.className = 'suggestion-item';
                div.textContent = movie;
                div.addEventListener('click', () => {
                    searchInput.value = movie;
                    suggestionsBox.classList.add('hidden');
                    getRecommendations(movie);
                });
                suggestionsBox.appendChild(div);
            });
            suggestionsBox.classList.remove('hidden');
        } else {
            suggestionsBox.classList.add('hidden');
        }
    });

    // Hide suggestions when clicking outside
    document.addEventListener('click', (e) => {
        if (e.target !== searchInput && e.target !== suggestionsBox) {
            suggestionsBox.classList.add('hidden');
        }
    });

    // Search button click
    searchBtn.addEventListener('click', () => {
        if (searchInput.value) {
            getRecommendations(searchInput.value);
            suggestionsBox.classList.add('hidden');
        }
    });

    // Enter key press
    searchInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter' && searchInput.value) {
            getRecommendations(searchInput.value);
            suggestionsBox.classList.add('hidden');
        }
    });

    // Fetch recommendations from backend
    function getRecommendations(title) {
        // UI updates
        resultsSection.classList.add('hidden');
        errorMsg.classList.add('hidden');
        loading.classList.remove('hidden');
        grid.innerHTML = '';

        fetch('/api/recommend', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ title: title })
        })
        .then(res => {
            if (!res.ok) {
                throw new Error('Movie not found or server error');
            }
            return res.json();
        })
        .then(data => {
            loading.classList.add('hidden');
            if (data.error) {
                showError(data.error);
            } else {
                renderRecommendations(data.recommendations);
            }
        })
        .catch(err => {
            loading.classList.add('hidden');
            showError("Could not find recommendations for this movie. Try another one!");
            console.error(err);
        });
    }

    // Render cards to the DOM
    function renderRecommendations(movies) {
        resultsSection.classList.remove('hidden');
        
        movies.forEach((movie, index) => {
            const card = document.createElement('div');
            card.className = 'card';
            // Stagger animations
            card.style.animationDelay = `${index * 0.15}s`;
            
            card.innerHTML = `
                <h3>${movie.title}</h3>
                <span class="genre">${movie.genres}</span>
                <p>${movie.description}</p>
            `;
            
            // Add click interaction to cards to find similar movies to the recommendation
            card.addEventListener('click', () => {
                searchInput.value = movie.title;
                getRecommendations(movie.title);
                window.scrollTo({ top: 0, behavior: 'smooth' });
            });

            grid.appendChild(card);
        });
    }

    function showError(msg) {
        errorMsg.textContent = msg;
        errorMsg.classList.remove('hidden');
    }
});
