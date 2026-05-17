def detect_topic(user_input):
    if not user_input.strip():
        return "general"

    user_input = user_input.lower()

    topics = {
        "sports": ["cricket", "football", "match", "player"],
        "technology": ["ai", "python", "coding", "software"],
        "movies": ["movie", "cinema", "actor", "film"],
        "education": ["exam", "college", "study", "subject"]
    }

    scores = {}

    for topic, keywords in topics.items():
        scores[topic] = 0

        for keyword in keywords:
            if keyword in user_input:
                scores[topic] += 1

    best_topic = max(scores, key=scores.get)

    if scores[best_topic] == 0:
        return "general"

    return best_topic