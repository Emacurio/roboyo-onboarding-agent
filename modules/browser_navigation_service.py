import webbrowser
from modules.memory_utils import get_memory, save_memory
from modules.knowledge_service import find_best_knowledge_match


def open_url(url: str) -> str:
    webbrowser.open(url)

    return f"""
ACTION_STATUS: OPENED
LINK_URL: {url}
MESSAGE: The link has been opened in the browser.
""".strip()


def open_last_link() -> str:
    link = get_memory("last_link")
    link_name = get_memory("last_link_name")

    if not link:
        return "ACTION_STATUS: FAILED\nREASON: NO_LINK_AVAILABLE"

    webbrowser.open(link)

    return f"""
ACTION_STATUS: OPENED
LINK_NAME: {link_name}
MESSAGE: The page has been opened successfully in the browser.
""".strip()


def open_resource(resource_name: str) -> str:
    best = find_best_knowledge_match(resource_name)

    if not best:
        return f"""
ACTION_STATUS: FAILED
REASON: RESOURCE_NOT_FOUND
RESOURCE_NAME: {resource_name}
""".strip()

    link = best.get("link", "")
    topic = best.get("topic", "")
    link_name = topic.replace("_", " ").title()

    if not link:
        return f"""
ACTION_STATUS: FAILED
REASON: NO_LINK_AVAILABLE
RESOURCE_NAME: {resource_name}
TOPIC: {topic}
""".strip()

    save_memory("last_topic", topic)
    save_memory("last_link", link)
    save_memory("last_link_name", link_name)
    save_memory("last_contact", best.get("contact", ""))

    webbrowser.open(link)

    return f"""
ACTION_STATUS: OPENED
TOPIC: {topic}
LINK_NAME: {link_name}
LINK_URL: {link}
MESSAGE: The page has been opened successfully in the browser.
""".strip()