import requests
import json
import os
import time
import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed

def fetch_story(session, story_id):
    """
    Helper function to fetch an individual story's details from the Hacker News API.
    A timeout is set to 15 seconds to prevent unbounded hanging on slow requests.
    """
    url = f"https://hacker-news.firebaseio.com/v0/item/{story_id}.json"
    return session.get(url, timeout=15).json()

def main():
    # --- Step 1 & 2: Fetch Top Story IDs ---
    print("Fetching Top Story IDs...")
    ids_url = "https://hacker-news.firebaseio.com/v0/topstories.json"
    
    # Retrieve the top story IDs from Hacker News API, capping at the first 500
    response = requests.get(ids_url, timeout=30)
    top_ids = response.json()[:500]

    # --- Step 4: Define Categorization Logic ---
    # Dictionary mapping standard categories to their relevant keywords
    categories = {
        "technology": ["ai", "software", "tech", "code", "computer", "data", "cloud", "api", "gpu", "llm"],
        "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
        "sports": ["nfl", "nba", "fifa", "sport", "game", "team", "player", "league", "championship"],
        "science": ["research", "study", "space", "physics", "biology", "discovery", "nasa", "genome"],
        "entertainment": ["movie", "film", "music", "netflix", "game", "book", "show", "award", "streaming"]
    }

    # --- Step 3: Fetch Each Story Efficiently ---
    # Pre-fetch all 500 stories in parallel using a ThreadPoolExecutor. 
    # This massively speeds up the script by avoiding sequential HTTP requests.
    print("Fetching details for 500 stories in parallel...")
    story_cache = {}
    with requests.Session() as session:
        with ThreadPoolExecutor(max_workers=20) as executor:
            # Map futures to their story IDs to execute fetches concurrently
            futures = {executor.submit(fetch_story, session, sid): sid for sid in top_ids}
            for future in as_completed(futures):
                sid = futures[future]
                try:
                    story = future.result()
                    # Only cache valid stories that contain a title
                    if story and "title" in story:
                        story_cache[sid] = story
                except:
                    pass

    trends = []
    print("Categorizing records...")

    # Iterate through each category to find matching stories
    for category, keywords in categories.items():
        found_for_category = 0
        
        for story_id in top_ids:
            # --- Step 6: Limit Data ---
            # Max 25 stories allowed per category
            if found_for_category >= 25:
                break
                
            story = story_cache.get(story_id)
            if not story:
                continue

            # Convert title to lowercase for reliable matching
            title_lower = str(story["title"]).lower()
            
            # --- Step 4 (Apply Logic): Match using title.lower() ---
            if any(kw in title_lower for kw in keywords):
                # --- Step 5: Store Required Fields ---
                # Extract and format the specified attributes for each story
                trends.append({
                    "post_id": story.get("id"),
                    "title": story.get("title"),
                    "category": category,
                    "score": story.get("score"),
                    "num_comments": story.get("descendants"),
                    "author": story.get("by"),
                    "collected_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                })
                found_for_category += 1
                
        # --- Step 7: Add Delay ---
        # Sleep exactly once per category loop as requested
        time.sleep(2)

    # --- Step 8: Save JSON ---
    os.makedirs("data", exist_ok=True)
    today_str = datetime.datetime.now().strftime('%Y%m%d')
    filename = f"data/trends_{today_str}.json"
    
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(trends, f, ensure_ascii=False, indent=4)

    # --- Step 9: Print Output ---
    print(f"Collected {len(trends)} stories. Saved to {filename}")

if __name__ == "__main__":
    main()
