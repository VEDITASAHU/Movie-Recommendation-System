import math
from dataset import movies, user_ratings

def get_genres_similarity(genres1, genres2):
    """Calculate cosine similarity based on two lists of genres."""
    set1 = set(genres1)
    set2 = set(genres2)
    intersection = len(set1.intersection(set2))
    
    if not genres1 or not genres2:
        return 0.0
    
    magnitude1 = math.sqrt(len(set1))
    magnitude2 = math.sqrt(len(set2))
    
    return intersection / (magnitude1 * magnitude2)

def recommend_similar_movies(movie_id, top_n=3):
    """Content-based filtering: recommend movies similar to the given movie_id."""
    if movie_id not in movies:
        print(f"Error: Movie ID {movie_id} not found.")
        return []
    
    target_genres = movies[movie_id]["genres"]
    
    similarities = []
    for m_id, m_info in movies.items():
        if m_id == movie_id:
            continue
            
        sim = get_genres_similarity(target_genres, m_info["genres"])
        if sim > 0:
            similarities.append((m_id, m_info["title"], sim))
            
    # Sort by similarity descending
    similarities.sort(key=lambda x: x[2], reverse=True)
    return similarities[:top_n]

def get_user_similarity(user1, user2):
    """Calculate cosine similarity between two users based on their ratings."""
    ratings1 = user_ratings.get(user1, {})
    ratings2 = user_ratings.get(user2, {})
    
    common_movies = set(ratings1.keys()).intersection(set(ratings2.keys()))
    if not common_movies:
        return 0.0
    
    dot_product = sum(ratings1[m] * ratings2[m] for m in common_movies)
    magnitude1 = math.sqrt(sum(rating**2 for rating in ratings1.values()))
    magnitude2 = math.sqrt(sum(rating**2 for rating in ratings2.values()))
    
    if magnitude1 == 0 or magnitude2 == 0:
        return 0.0
        
    return dot_product / (magnitude1 * magnitude2)

def recommend_movies_for_user(target_user, top_n=3):
    """Collaborative filtering: recommend movies to a user based on similar users' ratings."""
    if target_user not in user_ratings:
        print(f"Error: User {target_user} not found.")
        return []

    target_user_ratings = user_ratings[target_user]
    
    user_similarities = {}
    for other_user in user_ratings:
        if other_user == target_user:
            continue
        sim = get_user_similarity(target_user, other_user)
        if sim > 0:
            user_similarities[other_user] = sim
            
    movie_scores = {}
    movie_sim_sums = {}
    
    for other_user, sim in user_similarities.items():
        for m_id, rating in user_ratings[other_user].items():
            if m_id not in target_user_ratings:
                if m_id not in movie_scores:
                    movie_scores[m_id] = 0
                    movie_sim_sums[m_id] = 0
                
                movie_scores[m_id] += rating * sim
                movie_sim_sums[m_id] += sim
                
    recommendations = []
    for m_id, total_score in movie_scores.items():
        if movie_sim_sums[m_id] > 0:
            avg_predicted_rating = total_score / movie_sim_sums[m_id]
            recommendations.append((m_id, movies[m_id]["title"], avg_predicted_rating))
            
    # Sort by predicted rating descending
    recommendations.sort(key=lambda x: x[2], reverse=True)
    return recommendations[:top_n]
