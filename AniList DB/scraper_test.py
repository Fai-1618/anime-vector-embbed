import requests
import json

url = 'https://graphql.anilist.co'

query = '''
query ($search: String) {
    Media (search: $search, type: ANIME) {
        id
        title {
            romaji
            english
        }
        description
        tags {
            name
            rank
        }
    }
}
'''

variables = {
    'search': 'Jujutsu Kaisen'
}

payload = {
    'query': query,
    'variables': variables
}

response = requests.post(url, json=payload)

if response.status_code == 200:
    data = response.json()
    print(json.dumps(data, indent=4))
else:
    print(f"Request failed with status code: {response.status_code}")
    print("Error Details:", response.text)