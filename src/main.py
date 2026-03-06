import asyncio
import json
from typing import Dict

from src.client.vk_client import VKClient
from src.dossier_collector import DossierCollector


def save_dossier_to_json(dossier: Dict, filename: str = None):
    if not filename:
        user_id = dossier.get('user_id', 'unknown')
        filename = f"dossier_{user_id}.json"

    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(dossier, f, ensure_ascii=False, indent=2)

async def main():
    client = VKClient(10)
    dossier_collector = DossierCollector(client, 50, 20, 5)

    print("enter vk user ids/user short names (for example, id0,id1,id2): ")
    ids = input().replace(" ", "").split(",")

    for id in ids:
        dossier = await dossier_collector.collect(id)
        save_dossier_to_json(dossier)

if __name__ == "__main__":
    asyncio.run(main())
