# dataset.py

# Dictionary containing movie information
# Format: { movie_id: { "title": "Movie Title", "genres": ["Genre1", "Genre2"] } }
movies = {
    1: {"title": "The Matrix", "genres": ["Action", "Sci-Fi"]},
    2: {"title": "Inception", "genres": ["Action", "Adventure", "Sci-Fi"]},
    3: {"title": "The Dark Knight", "genres": ["Action", "Crime", "Drama"]},
    4: {"title": "Toy Story", "genres": ["Animation", "Adventure", "Comedy"]},
    5: {"title": "Finding Nemo", "genres": ["Animation", "Adventure", "Comedy"]},
    6: {"title": "The Godfather", "genres": ["Crime", "Drama"]},
    7: {"title": "Pulp Fiction", "genres": ["Crime", "Drama"]},
    8: {"title": "The Shawshank Redemption", "genres": ["Drama"]},
    9: {"title": "Forrest Gump", "genres": ["Drama", "Romance"]},
    10: {"title": "The Terminator", "genres": ["Action", "Sci-Fi"]},
    11: {"title": "3 Idiots", "genres": ["Comedy", "Drama"]},
    12: {"title": "Sholay", "genres": ["Action", "Adventure", "Drama"]},
    13: {"title": "Dangal", "genres": ["Action", "Drama", "Biography"]},
    14: {"title": "Dilwale Dulhania Le Jayenge", "genres": ["Romance", "Drama"]}
}

# User ratings dictionary
# Format: { "UserX": { movie_id: rating, ... } }
# Ratings are from 1.0 to 5.0
user_ratings = {
    "Alice": {
        1: 5.0, 2: 4.5, 3: 4.0, 10: 4.5
    },
    "Bob": {
        4: 5.0, 5: 4.5, 9: 4.0
    },
    "Charlie": {
        6: 5.0, 7: 4.5, 8: 5.0, 3: 4.0
    },
    "David": {
        1: 4.0, 2: 5.0, 10: 4.0, 3: 4.5
    },
    "Eve": {
        4: 4.0, 5: 5.0, 9: 4.5, 8: 3.0, 14: 4.5
    },
    "Rahul": {
        11: 5.0, 12: 5.0, 13: 4.5, 14: 5.0, 3: 4.0
    }
}
