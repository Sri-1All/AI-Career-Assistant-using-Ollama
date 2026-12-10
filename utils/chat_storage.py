
import json
import uuid
from pathlib import Path
from datetime import datetime


# Project storage location
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data"
HISTORY_FILE = DATA_DIR / "chat_history.json"


def load_conversations():
    """Load saved conversations."""

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    if not HISTORY_FILE.exists():
        return []

    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return []


def save_conversations(conversations):
    """Save conversations to JSON."""

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(
            conversations,
            file,
            indent=4,
            ensure_ascii=False
        )


def create_conversation():
    """Create a new conversation."""

    now = datetime.now().isoformat()

    conversation = {
        "id": str(uuid.uuid4()),
        "title": "New Chat",
        "messages": [],
        "created_at": now,
        "updated_at": now
    }

    conversations = load_conversations()
    conversations.insert(0, conversation)

    save_conversations(conversations)

    return conversation


def update_conversation(conversation):
    """Update an existing conversation."""

    conversations = load_conversations()

    for index, item in enumerate(conversations):
        if item["id"] == conversation["id"]:
            conversation["updated_at"] = datetime.now().isoformat()
            conversations[index] = conversation
            break

    save_conversations(conversations)


def delete_conversation(conversation_id):
    """Delete a conversation."""

    conversations = load_conversations()

    conversations = [
        item for item in conversations
        if item["id"] != conversation_id
    ]

    save_conversations(conversations)


def rename_conversation(conversation_id, new_title):
    """Rename a conversation."""

    conversations = load_conversations()

    for conversation in conversations:
        if conversation["id"] == conversation_id:
            conversation["title"] = new_title.strip()
            conversation["updated_at"] = datetime.now().isoformat()
            break

    save_conversations(conversations)
