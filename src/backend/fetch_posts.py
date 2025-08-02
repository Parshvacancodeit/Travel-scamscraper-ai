from reddit_client import get_reddit_instance
from filter_utils import is_relevant_post

def fetch_reddit_posts(keywords=["thailand"], subreddits=["travel", "solotravel"], limit=50):
    reddit = get_reddit_instance()
    all_results = []

    for keyword in keywords:
        for subreddit in subreddits:
            print(f"🔍 Searching '{keyword}' in r/{subreddit}")
            try:
                for post in reddit.subreddit(subreddit).search(keyword, sort="relevance", limit=limit):
                    if is_relevant_post(post, focus=keyword.lower()):
                        all_results.append({
                            "title": post.title,
                            "url": post.url,
                            "subreddit": subreddit,
                            "score": post.score,
                            "selftext": post.selftext,
                            "created_utc": post.created_utc
                        })
            except Exception as e:
                print(f"⚠️ Error fetching from r/{subreddit}: {e}")
    
    return all_results
