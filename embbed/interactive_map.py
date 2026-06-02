import json
import csv
import numpy as np
import plotly.express as px
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans

input_filename = "anime_embeddings.json"
OUTPUT_FILE = "../anime_clusters_export.txt"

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

print("Running K-Means clustering algorithm...")
num_clusters = 10
kmeans = KMeans(n_clusters=num_clusters, n_init='auto', random_state=42)
kmeans.fit(X)

cluster_labels = [f"Cluster {label + 1}" for label in kmeans.labels_]

print("Exporting data...")

grouped_clusters = {i: [] for i in range(10)}
for title, label in zip(titles, kmeans.labels_):
    grouped_clusters[label].append(title)

with open(OUTPUT_FILE, 'w', newline='', encoding='utf-8') as f:
    for cluster_id in range(10):
        shows_in_cluster = grouped_clusters[cluster_id]

        f.write(f"CLUSTER {cluster_id + 1} ({len(shows_in_cluster)} shows):\n")
        f.write("-" * 60 + "\n")
        for show in shows_in_cluster:
            f.write(f"{show}\n")  
        f.write("\n" + "=" * 60 + "\n\n")


print("Transforming 384d points to 3d using PCA...")
pca = PCA(n_components=3, random_state=42)
X_3d = pca.fit_transform(X)

print("Building interactive map...")

fig = px.scatter_3d(
    x=X_3d[:, 0],
    y=X_3d[:, 1],
    z=X_3d[:, 2],
    color=cluster_labels,
    hover_name=titles,
    title="Anime Semantic Vector Space{Interactive Map}",
    labels={'x': 'Component 1 (X)', 'y' : 'Component 2 (Y)', 'z' : 'Component 3 (Z)', 'color' : 'Niche'},
    template="plotly_dark",
    color_discrete_sequence=px.colors.qualitative.Pastel
)

fig.update_traces(
    marker=dict(size=5, opacity=0.8, line=dict(width=0)),
    selector=dict(mode='markers')
)

fig.update_layout(
    scene=dict(
        xaxis=dict(showbackground=False),
        yaxis=dict(showbackground=False),
        zaxis=dict(showbackground=False)
    )
)

print("launching interactive graph in your web browser...")
fig.show()