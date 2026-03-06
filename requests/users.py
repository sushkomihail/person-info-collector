from typing import List, Dict

from client.vk_client import VKClient


def get_user_info(client: VKClient, user_ids: List[str], fields: List[str] = None) -> List[Dict]:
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

def get_user_friends(self, user_id: str, fields: List[str] = None) -> List[Dict]:
    params = {
        'user_id': user_id,
        'fields': ','.join(fields or ['first_name', 'last_name', 'photo_100']),
        'order': 'name'
    }

    response = self._make_request('friends.get', params)
    return response.get('items', []) if response else []


def get_user_groups(self, user_id: str) -> List[Dict]:
    params = {
        'user_id': user_id,
        'extended': 1,
        'fields': ['name', 'screen_name', 'photo_100', 'members_count']
    }

    response = self._make_request('groups.get', params)
    return response.get('items', []) if response else []

def get_user_wall_posts(self, user_id: str, count: int = 10) -> List[Dict]:
    params = {
        'owner_id': user_id,
        'count': min(count, 100),
        'extended': 1
    }

    response = self._make_request('wall.get', params)
    return response.get('items', []) if response else []


