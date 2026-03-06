import requests
import time
import json
from datetime import datetime
from typing import List, Dict, Any, Optional
import logging
import config


class VKClient:
    def __init__(self, timeout: int):
        self.timeout = timeout

    def make_request(self, method: str, params: Dict[str, Any]) -> Optional[Dict]:
        params["access_token"] = config.api_key
        params["v"] = config.api_version

        try:
            url = config.base_url + method
            response = requests.get(url, params=params, timeout=self.timeout)
            response.raise_for_status()
            data = response.json()
            return data.get('response')
        except requests.exceptions.RequestException as e:
            print(f"Request failed: {e}")
            return None
        except ValueError as e:
            print(f"JSON decode error: {e}")
            return None
