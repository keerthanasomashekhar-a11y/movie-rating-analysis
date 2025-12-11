from flask import Flask, jsonify
from flask_cors import CORS
import csv
import os
from collections import defaultdict

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Global data storage
movies_data = {}
ratings_data = defaultdict(list)

def load_data():
    """Load movie and rating data from CSV files"""
    global movies_data, ratings_data
    
    # Load movies data
    with open('ml-100k/u.item', 'r', encoding='ISO-8859-1') as f:
        reader = csv.reader(f, delimiter='|')
        for row in reader:
            if len(row) >= 2:
                movie_id = int(row[0])
                movie_title = row[1]
                movies_data[movie_id] = movie_title
    
    # Load ratings data
    with open('ml-100k/u.data', 'r') as f:
        reader = csv.reader(f, delimiter='\t')
        for row in reader:
            if len(row) >= 4:
                user_id = int(row[0])
                movie_id = int(row[1])
                rating = int(row[2])
                ratings_data[movie_id].append(rating)

def calculate_top_movies(min_ratings=10):
    """Calculate top movies based on average ratings"""
    movie_stats = []
    
    for movie_id, ratings in ratings_data.items():
        if len(ratings) >= min_ratings:
            avg_rating = sum(ratings) / len(ratings)
            movie_title = movies_data.get(movie_id, "Unknown Movie")
            movie_stats.append({
                'movie_id': movie_id,
                'movie_title': movie_title,
                'avg_rating': round(avg_rating, 2),
                'num_ratings': len(ratings)
            })
    
    # Sort by average rating (descending)
    movie_stats.sort(key=lambda x: x['avg_rating'], reverse=True)
    return movie_stats[:10]  # Top 10 movies

# Load data on startup
load_data()

@app.route("/")
def home():
    return jsonify({
        "message": "Movie Rating Analysis API", 
        "endpoints": ["/ratings", "/movies", "/search/<keyword>"]
    })

@app.route("/ratings")
def get_ratings():
    try:
        top_movies = calculate_top_movies()
        return jsonify(top_movies)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/movies")
def get_all_movies():
    try:
        all_movies = calculate_top_movies(min_ratings=1)
        return jsonify(all_movies)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/search/<keyword>")
def search_movies(keyword):
    try:
        keyword = keyword.lower()
        matched_movies = []
        
        for movie_id, ratings in ratings_data.items():
            movie_title = movies_data.get(movie_id, "")
            if keyword in movie_title.lower():
                avg_rating = sum(ratings) / len(ratings)
                matched_movies.append({
                    'movie_id': movie_id,
                    'movie_title': movie_title,
                    'avg_rating': round(avg_rating, 2),
                    'num_ratings': len(ratings)
                })
        
        # Sort by average rating (descending)
        matched_movies.sort(key=lambda x: x['avg_rating'], reverse=True)
        return jsonify(matched_movies)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True, host='127.0.0.1', port=5000)