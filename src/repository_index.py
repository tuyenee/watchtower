import json
import structlog
from src.view.repository_index import RepositoryIndexView
from src.repo import Repo
from src.service.repository_index import RepoIndexService

log = structlog.get_logger()

class RepoIndex:
    def __init__(self):
        self.service = RepoIndexService()

    def get_repo_by_id(self, id) -> Repo:
        repo_data = self.service.get_repo_data_by_id(id)
        if repo_data is not None:
            return Repo(
                name=repo_data["name"], 
                git_remote=repo_data["git_remote"],
                id=repo_data["id"],
                last_tested_tag=repo_data["last_tested_tag"],
                notes=repo_data["notes"] if "notes" in repo_data else ""
            )
        else:
            return None

    def add_repo(self, new_repo: Repo):
        new_repo_json = new_repo.to_json()
        return self.service.add_repo(new_repo_json)

    def render(self):
        RepositoryIndexView.render(self.service.data)

    def render_sidebar(self):
        RepositoryIndexView.render_sidebar(self.service.data)
