import json
import re
from pathlib import Path
from modules.memory_utils import save_memory


KNOWLEDGE_PATH = Path("modules/knowledge/onboarding_knowledge.json")


def load_knowledge() -> dict:
    if not KNOWLEDGE_PATH.exists():
        return {}

    with open(KNOWLEDGE_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def normalize_text(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"[^a-z0-9áéíóúñü\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text


def remove_opening_intent_words(query: str) -> str:
    query = normalize_text(query)

    stop_phrases = [
        "can you open",
        "could you open",
        "please open",
        "open the",
        "open",
        "i want the link of",
        "i want the link for",
        "i want",
        "give me the link to",
        "give me the link of",
        "give me the link for",
        "give me",
        "send me the link to",
        "send me the link of",
        "send me",
        "show me the",
        "show me",
        "where is the",
        "where is",
        "where can i find",
        "how can i access",
        "i need the",
        "i need",
        "the page",
        "page",
        "portal",
        "document",
        "link"
    ]

    for phrase in stop_phrases:
        query = query.replace(phrase, " ")

    query = re.sub(r"\s+", " ", query).strip()
    return query


def find_best_knowledge_match(query: str):
    knowledge = load_knowledge()

    if not knowledge:
        return None

    original_query = normalize_text(query)
    cleaned_query = remove_opening_intent_words(query)

    query_words = set(cleaned_query.split()) if cleaned_query else set(original_query.split())

    best_matches = []

    for topic, data in knowledge.items():
        description = data.get("description", "")
        link = data.get("link", "")
        contact = data.get("contact", "")
        keywords = data.get("keywords", [])

        topic_normalized = normalize_text(topic)
        topic_words = set(topic_normalized.split())

        score = 0

        # 1. Exact topic match has highest priority
        if topic_normalized == cleaned_query:
            score += 100

        # 2. Topic appears as phrase in original or cleaned query
        if topic_normalized in original_query:
            score += 60

        if topic_normalized in cleaned_query:
            score += 70

        # 3. Exact keyword phrase match
        for keyword in keywords:
            keyword_normalized = normalize_text(keyword)

            if not keyword_normalized:
                continue

            if keyword_normalized == cleaned_query:
                score += 90

            elif keyword_normalized in cleaned_query:
                score += 55

            elif keyword_normalized in original_query:
                score += 45

        # 4. Topic word overlap
        topic_overlap = query_words.intersection(topic_words)
        score += len(topic_overlap) * 12

        # 5. Keyword word overlap
        keyword_words = set()

        for keyword in keywords:
            keyword_words.update(normalize_text(keyword).split())

        keyword_overlap = query_words.intersection(keyword_words)
        score += len(keyword_overlap) * 8

        # 6. Description/contact weak overlap
        searchable_text = normalize_text(
            " ".join([
                description,
                contact
            ])
        )

        searchable_words = set(searchable_text.split())
        weak_overlap = query_words.intersection(searchable_words)
        score += len(weak_overlap) * 1

        # 7. Special onboarding boost
        lost_signals = [
            "dont know how to start",
            "don't know how to start",
            "where to start",
            "how to start",
            "lost",
            "confused",
            "not sure",
            "first day",
            "new joiner",
            "getting started",
            "help me start"
        ]

        if topic == "onboarding checklist":
            for signal in lost_signals:
                if normalize_text(signal) in original_query:
                    score += 50

        if score > 0:
            best_matches.append({
                "topic": topic,
                "score": score,
                "description": description,
                "link": link,
                "contact": contact
            })

    if not best_matches:
        return None

    best_matches = sorted(
        best_matches,
        key=lambda x: x["score"],
        reverse=True
    )

    return best_matches[0]


def search_onboarding_knowledge(query: str) -> str:
    best = find_best_knowledge_match(query)

    if not best:
        return "NO_INFORMATION_FOUND"

    link_name = best["topic"].replace("_", " ").title()

    save_memory("last_topic", best["topic"])
    save_memory("last_link", best["link"])
    save_memory("last_link_name", link_name)
    save_memory("last_contact", best["contact"])

    response = f"""
TOPIC: {best["topic"]}
DESCRIPTION: {best["description"]}
LINK_NAME: {link_name}
LINK_URL: {best["link"]}
CONTACT: {best["contact"]}
HAS_LINK: {"YES" if best["link"] else "NO"}
HAS_CONTACT: {"YES" if best["contact"] else "NO"}
""".strip()

    return response