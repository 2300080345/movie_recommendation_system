import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import os

class MovieRecommender:
    def __init__(self, data_path='data/movies.csv'):
        self.data_path = data_path
        self.movies_df = None
        self.similarity_matrix = None
        self.load_data()

    def load_data(self):
        if not os.path.exists(self.data_path):
            print(f"Data file {self.data_path} not found.")
            return

        self.movies_df = pd.read_csv(self.data_path)
        
        # Helper function to extract genres from the JSON string
        import json
        def extract_genres(genre_str):
            try:
                genres = json.loads(genre_str)
                return ", ".join([g['name'] for g in genres])
            except:
                return ""

        self.movies_df['genres_parsed'] = self.movies_df['genres'].apply(extract_genres)
        self.movies_df['overview'] = self.movies_df['overview'].fillna('')
        
        # Combine genres and overview for content-based filtering
        self.movies_df['combined_features'] = self.movies_df['genres_parsed'] + " " + self.movies_df['overview']
        
        # Compute TF-IDF matrix
        tfidf = TfidfVectorizer(stop_words='english')
        tfidf_matrix = tfidf.fit_transform(self.movies_df['combined_features'])
        
        # Compute Cosine Similarity matrix
        self.similarity_matrix = cosine_similarity(tfidf_matrix, tfidf_matrix)

    def get_all_movies(self):
        if self.movies_df is not None:
            return self.movies_df['title'].tolist()
        return []

    def get_recommendations(self, title, top_n=5):
        if self.movies_df is None or self.similarity_matrix is None:
            return []

        # Find the index of the movie in the dataframe
        idx_series = self.movies_df.index[self.movies_df['title'].str.lower() == title.lower()]
        if len(idx_series) == 0:
            return []
        
        idx = idx_series[0]

        # Get similarity scores for this movie
        sim_scores = list(enumerate(self.similarity_matrix[idx]))
        
        # Sort movies based on similarity scores
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
        
        # Get top N similar movies (excluding the movie itself)
        sim_scores = sim_scores[1:top_n+1]
        
        # Get movie indices
        movie_indices = [i[0] for i in sim_scores]
        
        # Return list of dicts with title, genres, description
        recs_df = self.movies_df.iloc[movie_indices][['title', 'genres_parsed', 'overview']].copy()
        recs_df.rename(columns={'genres_parsed': 'genres', 'overview': 'description'}, inplace=True)
        recommendations = recs_df.to_dict('records')
        return recommendations

# Singleton instance to be used by the app
recommender = MovieRecommender()
