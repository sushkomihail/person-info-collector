import json
from typing import Dict


def save_dossier_to_json(dossier: Dict, filename: str = None):
    if not filename:
        user_id = dossier.get('user_id', 'unknown')
        filename = f"dossier_{user_id}.json"

    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(dossier, f)

def main():
    pass

if __name__ == "__main__":
    main()
