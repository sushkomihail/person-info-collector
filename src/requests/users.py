from typing import List, Dict

from src.client.vk_client import VKClient


async def get_user_info(client: VKClient, user_ids: List[str], fields: List[str] = None) -> List[Dict]:
    if not user_ids:
        return []

    default_fields = [
        "first_name", "last_name", "sex", "bdate", "city", "country", "photo_100", "photo_200",
        "contacts", "education", "universities", "schools", "status", "relation"
    ]

    params = {
        'user_ids': ','.join(user_ids),
        'fields': ','.join(fields or default_fields),
        'name_case': 'nom'
    }

    return client.make_request('users.get', params) or []

async def get_user_friends(client: VKClient, user_id: str, fields: List[str] = None) -> List[Dict]:
    params = {
        'user_id': user_id,
        'fields': ','.join(fields or ['first_name', 'last_name', 'photo_100']),
        'order': 'name'
    }

    response = client.make_request('friends.get', params)
    return response.get('items', []) if response else []


async def get_user_groups(client: VKClient, user_id: str) -> List[Dict]:
    params = {
        'user_id': user_id,
        'extended': 1,
        'fields': ['name', 'screen_name', 'photo_100', 'members_count']
    }

    response = client.make_request('groups.get', params)
    return response.get('items', []) if response else []

async def get_user_wall_posts(client: VKClient, user_id: str, count: int = 10) -> List[Dict]:
    params = {
        'owner_id': user_id,
        'count': min(count, 100),
        'extended': 1
    }

    response = client.make_request('wall.get', params)
    return response.get('items', []) if response else []


