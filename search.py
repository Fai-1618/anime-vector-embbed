import json
import numpy as np

input_filename = "anime_embeddings.json"
with open(input_filename, 'r', encoding='utf-8') as f:
    anime_data = json.load(f)

def calculate_similarity(vec_a, vec_b):
    a = np.array(vec_a)
    b = np.array(vec_b)

    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

while True:
    target_show = input("Enter show name (E to exit): ").strip()
    if target_show == "E": break
    target_vector = None

    for anime in anime_data:
        title = anime['title']['english'] or anime['title']['romaji']
        if title and target_show.lower() in title.lower():
            target_vector = anime['embedding']
            print(f"\nTarget locked: {title}")
            break

    if target_vector is None:
        print(f"Could not find '{target_show}' in dataset. Try another title")
    else:
        print("Calculating geometric distances across the database...\n")
        recommendations = []

        for anime in anime_data:
            title = anime['title']['english'] or anime['title']['romaji']

            if title and target_show.lower() not in title.lower():
                similarity_score = calculate_similarity(target_vector, anime['embedding'])
                recommendations.append((title, similarity_score))
        
        recommendations.sort(key=lambda x: x[1], reverse=True)

        print("--- TOP 10 MOST SIMILIAR ANIME ---")
        for i in range(10):
            title, score = recommendations[i]
            print(f"{i+1}. {title} (Match: {score * 100:.1f}%)")