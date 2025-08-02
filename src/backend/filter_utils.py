def is_relevant_post(post, focus="thailand"):
    title = post.title.lower()
    body = post.selftext.lower()
    content = f"{title} {body}"

    if focus not in content:
        return False

    # Tune keywords later — can be externalized
    important_keywords = ["scam", "travel", "tip", "experience", "hotel", "review", "food", "problem"]

    match_count = sum(1 for word in important_keywords if word in content)
    return match_count >= 2
