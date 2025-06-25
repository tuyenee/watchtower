import streamlit as st
import structlog
from src.repo import Repo
from src.git_repo import GitRepository
from src.repository_index import RepoIndex

log = structlog.get_logger()

class RepoView:
    def __init__(self):
        pass
    
    @staticmethod  
    def create_repo():
        st.write("# RepoMonitor 👋")
        git_url = st.text_input("Git URL", value="https://github.com/nextcloud/tables")
        last_tested_tag = st.text_input("Last tested tag", value="~")
        if st.button("Init!"):
            git_url_split = git_url.split("/")
            # github.com/nextcloud/server -> repo_path = nextcloud_server
            repo_id = f"{git_url_split[-2]}_{git_url_split[-1]}"
            repo_name = f"{git_url_split[-2]} {git_url_split[-1]}".capitalize()
            new_repo = Repo(name=repo_name, git_remote=git_url, id=repo_id, last_tested_tag=last_tested_tag)
            
            # Check if the local repo exists, if not, clone
            if new_repo.exist():
                st.write("Repo has been initiated already.")
            else:
                st.write("Repo is not present, cloning from Git URL.")
                git_repo = GitRepository(repo_path=new_repo.path)
                git_repo.clone_repo(f"{git_url}.git")
                st.write("Cloned successfully.")
            
            # if new repo is not present in index, add it
            repo_index = RepoIndex()
            if repo_index.get_repo_by_id(repo_id) is None:
                log.debug("New repo was not found in Index, adding it")
                repo_index.add_repo(new_repo=new_repo)
                

    @staticmethod
    def render():
        st.write("Render repo details")