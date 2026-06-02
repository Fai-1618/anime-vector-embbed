import json
from pyvis.network import Network

input_filename = "anime_embeddings.json"

print("Loading database...")

with open(input_filename, 'r', encoding='utf-8') as f:
    anime_data = json.load(f)

print("Booting physics engine...")
net = Network(height='100vh', width='100%', bgcolor='#111111', font_color='white', select_menu=True, cdn_resources='remote')

added_tags = set()

print("Building nodes and weaving edges...")
for anime in anime_data[:100]:
    title = anime['title']['english'] or anime['title']['romaji']
    if not title:
        continue
    
    net.add_node(title, label=title, color= '#3b82f6', size=25, shape='dot')
    tags = anime.get('tags', [])[:5]
    for tag in tags:
        tag_name = tag['name']

        if tag_name not in added_tags:
            net.add_node(tag_name, label=tag_name, color='#f97316', size=15, shape='square')
            added_tags.add(tag_name)
        
        net.add_edge(title, tag_name, color='#444444')

net.repulsion(node_distance=150, spring_length=200)

print("Rendering HTML and launching browser...")
net.write_html("anime_network.html")