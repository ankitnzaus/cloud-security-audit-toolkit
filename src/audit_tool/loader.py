import json
from pathlib import Path


def load_config(file_path: str) -> dict:
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    if path.suffix.lower() != ".json":
        raise ValueError("Only JSON files are supported in this version.")

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)
