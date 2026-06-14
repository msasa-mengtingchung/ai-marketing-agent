import json
import os

MEMORY_FILE = "memory.json"


def load_memory():
    if not os.path.exists(MEMORY_FILE):
        return {}

    try:
        with open(MEMORY_FILE, "r") as f:
            content = f.read().strip()

            if not content:  # 👈 IMPORTANT FIX
                return {}

            return json.loads(content)

    except json.JSONDecodeError as e:
        raise ValueError(f"[MEMORY ERROR] Corrupted JSON in {MEMORY_FILE}: {e}")

def save_memory(data):
    tmp_file = MEMORY_FILE + ".tmp"

    try:
        with open(tmp_file, "w") as f:
            json.dump(data, f, indent=2)

        os.replace(tmp_file, MEMORY_FILE)

    except Exception as e:
        raise RuntimeError(f"[MEMORY ERROR] Failed to save memory: {e}")