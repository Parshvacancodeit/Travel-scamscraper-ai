# summarize_posts.py

import json
from ai.summarizer import summarize_text

def load_posts(filepath):
    with open(filepath, 'r') as file:
        return json.load(file)

def summarize_all(posts, max_posts=5):
    results = []
    for i, post in enumerate(posts[:max_posts]):
        text = post.get("title", "") + " " + post.get("selftext", "")
        summary = summarize_text(text)
        results.append({
            "original": text,
            "summary": summary
        })
    return results

if __name__ == "__main__":
    posts = load_posts("data/thailand_posts.json")
    summaries = summarize_all(posts)

    with open("output/thailand_summary.json", "w") as f:
        json.dump(summaries, f, indent=2)
    
    print("✅ Summaries saved to output/thailand_summary.json")
