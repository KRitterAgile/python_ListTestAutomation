import os

import requests

BASE_URL = os.environ.get("BASE_URL", "https://testlistengineapi.agile-ed.com/api")


class ListEngineClient:
    def __init__(self):
        self.base_url = BASE_URL.rstrip("/")
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})

    def get(self, path: str, **kwargs) -> requests.Response:
        return self.session.get(f"{self.base_url}/{path.lstrip('/')}", **kwargs)

    def post(self, path: str, json: dict = None, **kwargs) -> requests.Response:
        return self.session.post(f"{self.base_url}/{path.lstrip('/')}", json=json, **kwargs)

    def put(self, path: str, json: dict = None, **kwargs) -> requests.Response:
        return self.session.put(f"{self.base_url}/{path.lstrip('/')}", json=json, **kwargs)

    def delete(self, path: str, **kwargs) -> requests.Response:
        return self.session.delete(f"{self.base_url}/{path.lstrip('/')}", **kwargs)
