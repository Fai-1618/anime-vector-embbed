import json
import time
from sentence_transformers import SentenceTransformer

input_filename = "AniList DB/anime_dataset.json"
output_filename = "anime_embeddings.json"

print("Loading anime data...")

with open(input_filename, 'r', encoding='utf-8') as f:
    anime_data = json.load(f)

print("Flattening JSON into text strings...")
sentences_to_embed = []

for anime in anime_data:
    title = anime['title']['english'] or anime['title']['romaji']
    description = anime.get('description', '')
    tags = anime.get('tags', [])
    tag_strings = [f"{tag['name']} ({tag['rank']})" for tag in tags[:15]]
    tags_joined = ", ".join(tag_strings) 

    mushed_text = f"Title: {title}. Synopsis: {description}. Vibe and Tags: {tags_joined}."
    sentences_to_embed.append(mushed_text)

print(f"Successfully formatted {len(sentences_to_embed)} anime ready for embedding!")

print("Initializing local embedding engine...")

model = SentenceTransformer('all-MiniLM-L6-v2')

print("Computing multi-dimensional vectors (Running local inferance)...")
start_time = time.time()

embeddings = model.encode(sentences_to_embed)

end_time = time.time()

print(f"Successfully generated {len(embeddings)} vectors in {round(end_time - start_time, 2)} seconds!")

# Serialization and Storage

print("Mapping vector arrays back into our dataset...")

for i, anime in enumerate(anime_data):
    anime['embedding'] = embeddings[i].tolist()

print(f"Writing new dataset with vectors to {output_filename}...")
with open(output_filename, 'w', encoding='utf-8') as f:
    json.dump(anime_data, f, indent=4, ensure_ascii=False)

print("\nProcessing complete! You now have a vector-enabled database")

