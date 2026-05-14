import pandas as pd
import os
import random

def generate_sample_movies(num_movies=1000):
    adjectives = [
        "Dark", "Silent", "Hidden", "Lost", "Final", "First", "Last", "Secret", "Broken", "Fallen",
        "Rising", "Golden", "Crimson", "Shadow", "Neon", "Cyber", "Virtual", "Quantum", "Cosmic", "Solar",
        "Lunar", "Stellar", "Galactic", "Infinite", "Eternal", "Immortal", "Mortal", "Deadly", "Lethal", "Fatal",
        "Epic", "Legendary", "Mythic", "Mystic", "Magic", "Savage", "Wild", "Fierce", "Brave", "Bold",
        "Fearless", "Heroic", "Tragic", "Comic", "Romantic", "Dramatic", "Action", "Horror", "Sci-Fi", "Fantasy"
    ]
    
    nouns = [
        "Knight", "King", "Queen", "Prince", "Princess", "Hero", "Villain", "Warrior", "Fighter", "Soldier",
        "Spy", "Agent", "Detective", "Cop", "Robber", "Thief", "Assassin", "Ninja", "Samurai", "Pirate",
        "Alien", "Mutant", "Cyborg", "Robot", "Android", "Machine", "Computer", "AI", "Hacker", "Coder",
        "Star", "Planet", "Moon", "Sun", "Galaxy", "Universe", "Dimension", "Realm", "World", "Earth",
        "City", "Town", "Village", "Castle", "Fortress", "Tower", "Dungeon", "Cave", "Forest", "Mountain"
    ]
    
    genres_list = [
        "Action", "Adventure", "Sci-Fi", "Drama", "Comedy", "Thriller", "Horror", "Romance", "Mystery", "Crime",
        "Fantasy", "Animation", "Family", "History", "War", "Biography", "Musical", "Sport", "Western", "Documentary"
    ]
    
    plot_templates = [
        "A {} {} must save the {} from a {}.",
        "When a {} {} discovers a {}, they must fight for their life.",
        "In a world where {}s rule, one {} will rise up.",
        "The story of a {} {} and their journey to find the ultimate {}.",
        "A team of {} {}s are on a mission to destroy the {}."
    ]
    
    movies = []
    
    # Generate 1000 unique movies
    generated_titles = set()
    
    while len(movies) < num_movies:
        adj = random.choice(adjectives)
        noun = random.choice(nouns)
        title = f"The {adj} {noun}"
        
        if title in generated_titles:
            title = f"{adj} {noun}"
            if title in generated_titles:
                title = f"{title} {random.randint(1, 9)}"
                if title in generated_titles:
                    continue
        
        generated_titles.add(title)
        
        num_genres = random.randint(1, 3)
        movie_genres = ", ".join(random.sample(genres_list, num_genres))
        
        template = random.choice(plot_templates)
        desc = template.format(
            random.choice(adjectives).lower(),
            random.choice(nouns).lower(),
            random.choice(nouns).lower(),
            random.choice(nouns).lower()
        )
        
        movies.append({
            "id": len(movies) + 1,
            "title": title,
            "genres": movie_genres,
            "description": desc
        })

    df = pd.DataFrame(movies)
    
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/movies.csv', index=False)
    print(f"Successfully generated data/movies.csv with {len(df)} movies.")

if __name__ == "__main__":
    generate_sample_movies(1000)
