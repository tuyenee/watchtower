import json
import structlog
from src.view.repository_index import RepositoryIndexView
from src.repo import Repo

log = structlog.get_logger()

DEFAULT_STORAGE = "_data/repositories.json"

class RepoIndex:
    def __init__(self, index_file: str =DEFAULT_STORAGE):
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

    def get_list(self):
        # TODO: fix
        # repo_list = []
        # for i in self.data:
        #     repo_list.append(i['name'])
        # return repo_list
        pass
    
    def get_repo_by_id(self, id) -> Repo:
        if id in self.data:
            repo_data = self.data[id]
            return Repo(
                name=repo_data["name"], 
                git_remote=repo_data["git_remote"],
                id=repo_data["id"],
                last_tested_tag=repo_data["last_tested_tag"]
            )
        else:
            return None
        
    def add_repo(self, new_repo: Repo):
        new_repo_json = json.loads(new_repo.to_json())
        # self.data.append(new_repo_json)
        self.data[new_repo_json["id"]] = new_repo_json
        self._save()
        pass

    def _save(self): 
        content = json.dumps({
            "repositories": self.data
        })
        with open(self.storage, "w", encoding="utf-8") as file:
            file.write(content)
        pass

    def render(self):
        RepositoryIndexView.render(self)

    def render_sidebar(self):
        RepositoryIndexView.render_sidebar(self)
