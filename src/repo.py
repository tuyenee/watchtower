import os
import structlog
from src.service.repository_index import RepoIndexService

log = structlog.get_logger()
class Repo:
    STORAGE_PATH = "_data"
    def __init__(self, name, git_remote, id, last_tested_tag = None, notes: str = ""):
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
        self.notes = notes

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
            "notes": self.notes
        }
        return data

    def set_note(self, notes):
        log.debug(f"Setting note: {notes}")
        self.notes = notes
        return self._save()

    def set_last_tested(self, tag):
        log.debug(f"Setting tag as fully tested: {tag}")
        self.last_tested_tag = tag
        return self._save()

    def _save(self):
        repo_index_service = RepoIndexService()
        repo_index_service.update_repo(self.to_json())
