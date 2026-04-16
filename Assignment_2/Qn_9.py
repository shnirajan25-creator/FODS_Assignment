# Initialize empty dictionary to store movie details
movies = {}

# Loop to input details for 3 movies
for i in range(1, 4):
    print(f"\nEnter details for Movie {i}:")
    title = input("Title: ")
    director = input("Director: ")
    release_year = input("Release Year: ")
    rating = input("Rating (out of 10): ")
    
    # Store details in dictionary with title as key
    movies[title] = {
        "Director": director,
        "Release Year": release_year,
        "Rating": rating
    }

# Display the information neatly
print("\n--- Movie Details ---")
for title, details in movies.items():
    print(f"\nTitle: {title}")
    print(f"Director: {details['Director']}")
    print(f"Release Year: {details['Release Year']}")
    print(f"Rating: {details['Rating']}/10")