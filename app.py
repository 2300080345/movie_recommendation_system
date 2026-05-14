from flask import Flask, render_template, request, jsonify
from src.recommendation import recommender
import os

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/movies', methods=['GET'])
def get_movies():
    """Return a list of all movie titles for the search autocomplete."""
    movies = recommender.get_all_movies()
    return jsonify(movies)

@app.route('/api/recommend', methods=['POST'])
def recommend():
    """Receive a movie title and return top recommendations."""
    data = request.get_json()
    if not data or 'title' not in data:
        return jsonify({'error': 'No title provided'}), 400
    
    title = data['title']
    recommendations = recommender.get_recommendations(title, top_n=5)
    
    if not recommendations:
        return jsonify({'error': 'Movie not found or no recommendations available.'}), 404
        
    return jsonify({'recommendations': recommendations})

if __name__ == '__main__':
    # Make sure we load the data when starting the app
    if recommender.movies_df is None:
        recommender.load_data()
    app.run(debug=True, port=5000)
