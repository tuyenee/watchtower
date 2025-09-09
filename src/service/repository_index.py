import os, structlog, json

log = structlog.get_logger()
DEFAULT_STORAGE = "_data/repositories.json"

class RepoIndexService:
    """
    Storage data structure (repositories.json):
    {
        "repositories": {
            "nextcloud_tables": {
                "name": "Nextcloud tables",
                "git_remote": "https://github.com/nextcloud/tables.git",
                "id": "nextcloud_tables",
                "last_tested_tag": "v1.0.0-beta.3"
            },
        }
    }
    """
    
    def __init__(self, index_file: str = DEFAULT_STORAGE):
        self.storage = index_file
        try:
            with open(index_file, "r", encoding="utf-8") as file:
                data = json.load(file)  # Parse JSON
                self.data = data["repositories"]
                log.debug(f"Found repositories {self.data}")
        except FileNotFoundError:
            log.error(f"Error: File '{index_file}' not found.")
        except json.JSONDecodeError:
            log.error(f"Error: File '{index_file}' is not JSON valid")

    def get_repo_data_by_id(self, id) -> dict:
        if id in self.data:
            repo_data = self.data[id]
            return repo_data
        else:
            return None
        
    def add_repo(self, repo_data):
        self.data[repo_data["id"]] = repo_data
        return self._save()
    
    def update_repo(self, repo_data):
        repo_id = repo_data["id"]
        self.data[repo_id] = repo_data
        return self._save()
    
    def _save(self):
        content = json.dumps({
            "repositories": self.data
        })
        with open(self.storage, "w", encoding="utf-8") as file:
            file.write(content)