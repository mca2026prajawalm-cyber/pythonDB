
import json
import os
import tempfile
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data"

MENU_FILE = DATA_DIR / "menu.json"
ORDERS_FILE = DATA_DIR / "orders.json"


def initialize_storage():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    for file_path in [MENU_FILE, ORDERS_FILE]:
        if not file_path.exists():
            save_json(file_path, [])


def load_json(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError(f"{file_path.name} must contain a JSON list.")

        return data

    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON: {exc}") from exc

    except OSError as exc:
        raise RuntimeError(f"Could not read file: {exc}") from exc


def save_json(file_path, data):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=DATA_DIR,
            delete=False
        ) as temp_file:
            json.dump(data, temp_file, indent=4)
            temp_file.write("\n")
            temp_file.flush()
            os.fsync(temp_file.fileno())
            temp_path = Path(temp_file.name)

        os.replace(temp_path, file_path)

    except OSError as exc:
        if temp_path and temp_path.exists():
            temp_path.unlink()

        raise RuntimeError(f"Could not save file: {exc}") from exc


def load_menu():
    return load_json(MENU_FILE)


def save_menu(menu_items):
    save_json(MENU_FILE, menu_items)


def load_orders():
    return load_json(ORDERS_FILE)


def save_orders(orders):
    save_json(ORDERS_FILE, orders)

