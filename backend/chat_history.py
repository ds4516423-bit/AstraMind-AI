import json
from datetime import datetime
from backend.config import HISTORY_DIR


def save_chat(messages, name="AstraMind Chat"):
    """
    Save chat messages to a JSON file.
    """
    HISTORY_DIR.mkdir(parents=True, exist_ok=True)

    safe_name = "".join(c if c.isalnum() or c in "-_ " else "_" for c in name)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{safe_name}_{timestamp}.json"

    file_path = HISTORY_DIR / filename

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(messages, f, ensure_ascii=False, indent=2)

    return filename


def list_chats():
    """
    List all saved chat files.
    """
    if not HISTORY_DIR.exists():
        return []

    files = sorted(
        [p.name for p in HISTORY_DIR.glob("*.json")],
        reverse=True,
    )
    return files


def load_chat(filename):
    """
    Load a chat from a saved JSON file.
    """
    file_path = HISTORY_DIR / filename
    if not file_path.exists():
        return []

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, list) else []
    except Exception:
        return []
