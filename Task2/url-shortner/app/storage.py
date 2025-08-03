from datetime import datetime, UTC
from threading import Lock

class URLStorage:
    def __init__(self):
        self.data = {}
        self.lock = Lock()

    def save(self, short_code, url):
        with self.lock:
            self.data[short_code] = {
                "url": url,
                "clicks": 0,
                "created_at": datetime.now(UTC)
            }

    def get(self, short_code):
        return self.data.get(short_code)

    def increment_clicks(self, short_code):
        with self.lock:
            if short_code in self.data:
                self.data[short_code]["clicks"] += 1
