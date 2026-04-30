# Simple in-memory store (per session)
memory_store = {}


def save_memory(key: str, value):
    memory_store[key] = value


def get_memory(key: str):
    return memory_store.get(key)