import json
from pathlib import Path


path = "logs.json"

def logs(expression, result, path):

    LogPath = Path(path)

    if LogPath.exists():
        with LogPath.open("r", encoding="utf-8") as file:
            records = json.load(file)
    else:
        records = []

    records.append({
        "expression": expression,
        "result": result,
    })

    with LogPath.open("w", encoding="utf-8") as file:
        json.dump(records, file, ensure_ascii=False, indent=4)
        file.write("\n")