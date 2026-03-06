import asyncio
from typing import Dict, Any

from src.client.vk_client import VKClient
from src.requests import users


class DossierCollector:
    def __init__(self, client: VKClient, friends_limit: int, groups_limit: int, posts_limit: int):
        self.client = client
        self.friends_limit = friends_limit
        self.groups_limit = groups_limit
        self.posts_limit = posts_limit

    async def collect(self, user_id: str) -> Dict[str, Any]:
        dossier = {
            'user_id': user_id,
            'profile': {},
            'friends': [],
            'groups': [],
            'recent_posts': []
        }

        results = await asyncio.gather(
            users.get_user_info(self.client, [user_id]),
            users.get_user_friends(self.client, user_id),
            users.get_user_groups(self.client, user_id),
            users.get_user_wall_posts(self.client, user_id, self.posts_limit)
        )

        if results[0]:
            dossier['profile'] = results[0][0]

        dossier['friends'] = results[1][:self.friends_limit]
        dossier['groups'] = results[2][:self.groups_limit]
        dossier['recent_posts'] = results[3]
        return dossier