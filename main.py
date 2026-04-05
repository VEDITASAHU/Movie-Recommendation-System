import sys
from dataset import movies, user_ratings
from recommender import recommend_similar_movies, recommend_movies_for_user

def display_movies():
    print("\n--- Available Movies ---")
    for m_id, m_info in movies.items():
        genres_str = ", ".join(m_info["genres"])
        print(f"[{m_id}] {m_info['title']} ({genres_str})")

def display_users():
    print("\n--- Available Users ---")
    for user in user_ratings.keys():
        print(f"- {user}")

def run_content_based():
    display_movies()
    print("\nEnter a Movie ID to find similar movies (or 'q' to quit): ", end="")
    choice = input().strip()
    
    if choice.lower() == 'q':
        return
        
    try:
        movie_id = int(choice)
        if movie_id not in movies:
            print("Invalid Movie ID. Press Enter to return.")
            input()
            return
            
        print(f"\nTarget Movie: {movies[movie_id]['title']} (Genres: {', '.join(movies[movie_id]['genres'])})")
        print("Finding recommendations based on genres...")
        
        recs = recommend_similar_movies(movie_id)
        if not recs:
            print("No recommendations found.")
        else:
            print("\nRecommended Movies:")
            for rank, (r_id, r_title, r_sim) in enumerate(recs, 1):
                genres = ", ".join(movies[r_id]["genres"])
                print(f"{rank}. {r_title} (Genres: {genres}) - Similarity Score: {r_sim:.2f}")
                
        print("\nPress Enter to return to main menu.")
        input()
                
    except ValueError:
        print("Please enter a valid numeric ID. Press Enter to return.")
        input()

def run_collaborative():
    display_users()
    print("\nEnter a Username to find personalized recommendations (or 'q' to quit): ", end="")
    choice = input().strip()
    
    if choice.lower() == 'q':
        return
        
    if choice not in user_ratings:
        print("Invalid Username. Press Enter to return.")
        input()
        return
        
    print(f"\nUser: {choice}")
    print("Finding personalized recommendations based on similar user tastes...")
    
    recs = recommend_movies_for_user(choice)
    if not recs:
        print("No recommendations found (User might have rated all strongly-correlated movies).")
    else:
        print("\nRecommended Movies:")
        for rank, (r_id, r_title, r_score) in enumerate(recs, 1):
            genres = ", ".join(movies[r_id]["genres"])
            print(f"{rank}. {r_title} ({genres}) - Predicted Rating: {r_score:.2f} / 5.00")

    print("\nPress Enter to return to main menu.")
    input()

def main():
    while True:
        print("\n" + "="*45)
        print(" MOVIE RECOMMENDATION SYSTEM")
        print("="*45)
        print("1. Content-Based Filtering (By Genre)")
        print("2. Collaborative Filtering (By User Rating)")
        print("3. Exit")
        print("Choose an option: ", end="")
        
        choice = input().strip()
        
        if choice == '1':
            run_content_based()
        elif choice == '2':
            run_collaborative()
        elif choice == '3':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please choose 1, 2, or 3.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nExiting...")
        sys.exit(0)
