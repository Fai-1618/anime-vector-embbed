import requests
import json
import time
import os

url = 'https://graphql.anilist.co'

query = '''
query ($page: Int, $perPage: Int) {
    Page (page: $page, perPage: $perPage) {
        pageInfo {
            hasNextPage
            currentPage
        }
        media (type: ANIME, sort: POPULARITY_DESC) {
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
}
'''

current_page = 1
max_pages_to_scrape = 10
all_anime_data = []
output_filename = "AniList DB/anime_dataset.json"

print("Starting the AniList scraper...")

while current_page <= max_pages_to_scrape:
    print(f"Fetching Page {current_page}...")

    variables = {
        'page': current_page,
        'perPage': 50
    }

    payload = {
        'query': query,
        'variables': variables
    }

    response = requests.post(url, json=payload)

    if response.status_code == 200:
        data = response.json()

        media_list = data['data']['Page']['media']
        all_anime_data.extend(media_list)

        with open(output_filename, 'w', encoding='utf-8') as f:
            json.dump(all_anime_data, f, indent=4, ensure_ascii=False)
        
        print(f"✓ Page {current_page} saved to disk. Sleeping for 1 second...")

        hasNextPage = data['data']['Page']['pageInfo']['hasNextPage']
        if not hasNextPage:
            print("No more pages left to scrap!")
            break
        
        current_page += 1
        time.sleep(1)

    else:
        print(f"Request failed on page {current_page} with status code: {response.status_code}")
        print ("Error Details:", response.text)
        break

print(f"\nScraping complete! Saved {len(all_anime_data)} anime to {output_filename}")