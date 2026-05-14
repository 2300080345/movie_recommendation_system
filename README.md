# CineMatch Movie Recommendation System

CineMatch is a modern, responsive web application that provides movie recommendations using Machine Learning (Content-Based Filtering). It utilizes TF-IDF vectorization and Cosine Similarity to analyze movie plots and genres to find the best matches.

## Features
- **Smart Recommendations:** Uses Natural Language Processing (NLP) to suggest movies with similar plots and genres.
- **Dynamic UI:** A premium, dark-mode web interface with glassmorphism effects, built with HTML, CSS, and Vanilla JavaScript.
- **Fast Search:** Features an autocomplete search bar that queries the backend API in real time.
- **TMDB 5000 Dataset:** Pre-configured to support and parse the TMDB 5000 movies dataset.

## Project Structure
- `app.py`: The main Flask server application.
- `src/recommendation.py`: The core Machine Learning recommendation engine.
- `src/generate_data.py`: A script to generate a synthetic dataset if you don't have a CSV.
- `data/movies.csv`: The movie dataset.
- `templates/` & `static/`: Frontend HTML, CSS, and JS files.

## Installation

1. Clone this repository.
2. Ensure you have Python installed (v3.8+ recommended).
3. Install the dependencies:
   ```bash
   pip install -r src/requirements.txt
   ```

## Running the App

Start the Flask server from the root directory:
```bash
python app.py
```
Then, open your web browser and navigate to `http://127.0.0.1:5000`.

## How it Works
The application reads the dataset on startup, converts the movie genres and descriptions into mathematical vectors using `TfidfVectorizer`, and calculates a `cosine_similarity` matrix. When a user searches for a movie, the engine retrieves the top 5 most similar movies based on their angular distance in the vector space.
