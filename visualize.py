import json
import numpy as np
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA

input_filename = "anime_embeddings.json"

print("Loading vector database...")
with open(input_filename, 'r', encoding='utf-8') as f:
    anime_data = json.load(f)

matrix = []
titles = []

for anime in anime_data:
    title = anime['title']['english'] or anime['title']['romaji']
    if title and 'embedding' in anime:
        matrix.append(anime['embedding'])
        titles.append(title)

X = np.array(matrix)

# Dimensionality Reduction
print("Squashing 384 dimensions down to 2d using PCA...")
pca = PCA(n_components=2, random_state=42)
X_2d = pca.fit_transform(X)

# Plotting
print("Generating scatter plot...")
plt.figure(figsize=(14, 10))

# Draw points

plt.scatter(X_2d[:, 0], X_2d[:, 1], color='#3b82f6', alpha=0.7, edgecolors='b', s=60)

print("4. Labeling coordinate points...")
for i, title in enumerate(titles):
    plt.text(X_2d[i, 0] + 0.01, X_2d[i, 1] + 0.01, title, fontsize=3, alpha=0.85, wrap=True)

plt.xlabel("Principal Component 1 (X)", fontsize=12)
plt.ylabel("Principal Component 2 (Y)", fontsize=12)
plt.grid(True, linestyle='--', alpha=0.5)

print("Launching window. Render complete!")
plt.tight_layout()
plt.show()