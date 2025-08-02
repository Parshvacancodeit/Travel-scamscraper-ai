import os
import praw
from dotenv import load_dotenv
import json

# ✅ Load environment variables
load_dotenv()

# 🔐 Use env variables
reddit = praw.Reddit(
    client_id=os.getenv("CLIENT_ID"),
    client_secret=os.getenv("CLIENT_SECRET"),
    user_agent=os.getenv("USER_AGENT")
)

# ---- Configurable search parameters ----
SUBREDDITS = ["travel", "Thailand", "solotravel", "backpacking"]
SEARCH_TERMS = ["Thailand travel", "visiting Thailand", "Thailand scams", "Thailand trip"]
KEYWORDS = ["scam", "tip", "travel", "trip", "visit", "place", "location", "hotel", "food", "experience"]

# ---- Filter logic ----
def is_relevant(post):
    title = post.title.lower()
    body = post.selftext.lower()
    content = f"{title} {body}"

    if "thailand" not in title:
        return False

    matches = [kw for kw in KEYWORDS if kw in content]
    return len(matches) >= 2  # requires at least 2 keyword matches

# ---- Main scrape + filter loop ----
def scrape_posts():
    collected = []

    for subreddit in SUBREDDITS:
        for query in SEARCH_TERMS:
            print(f"Searching in r/{subreddit} for: '{query}'")
            results = reddit.subreddit(subreddit).search(query, limit=50)
            for post in results:
                if is_relevant(post):
                    collected.append({
                        "title": post.title,
                        "url": post.url,
                        "score": post.score,
                        "subreddit": subreddit,
                        "selftext": post.selftext,
                        "created_utc": post.created_utc
                    })

    return collected

# ---- Save to JSON ----
def save_posts(posts, filename):
    with open(filename, "w") as f:
        json.dump(posts, f, indent=2)

# ---- Run everything ----
if __name__ == "__main__":
    posts = scrape_posts()
    print(f"✅ Collected {len(posts)} relevant posts.")
    save_posts(posts, "data/thailand_posts.json")