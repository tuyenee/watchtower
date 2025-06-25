# This file was created to prevent git fetching too often
# But this is no longer needed
# We just fetch when the user manually triggers

from file import FileHandler

class RateLimitController:
    DEFAULT_STORAGE = "_data/rate_limit.json"
    
    def __init__(self, key, storage=DEFAULT_STORAGE):
        self.key = key
        self.storage = FileHandler(storage) 
        pass

    def _to_string(self) -> str:
        pass

    def save(self) -> None:
        pass
