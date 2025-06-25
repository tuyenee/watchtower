import os
import json

class Repo:
    STORAGE_PATH = "_data"
    def __init__(self, name, git_remote, id, last_tested_tag = None):
        """
        Represents a repository for metadata management

        Args:
            name (str): "i.e., Nextcloud tables",
            git_remote (str): i.e., https://github.com/nextcloud/tables.git,
            id (str): nextcloud_table,
            (optional) last_tested_tag (str): v0.8.0,
        """
        self.name = name
        self.git_remote = git_remote
        self.id = id
        self.last_tested_tag = last_tested_tag

    @property
    def storage_path(self) -> str:
        return f"{self.STORAGE_PATH}/{self.id}"
    
    def exist(self) -> bool:
        return os.path.isdir(self.storage_path)
    
    def to_json(self) -> str:
        data = {
            "name": self.name,
            "git_remote": self.git_remote,
            "id": self.id,
            "last_tested_tag": self.last_tested_tag,
        }
        return json.dumps(data)