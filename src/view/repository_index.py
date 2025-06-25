import streamlit as st
from src.constant import REPO_URL_QUERY_TARGET, REPO_URL_SLUG

class RepositoryIndexView:
    def __init__(self):
        pass
    
    @staticmethod
    def render(repo_list):
        """
        Render a list of repositories

        Args:
            repo_list (list): List of repo metadata objects (dict, see repositories.json).
        """
        for repo in repo_list.data:
            repo_name = repo["name"]
            st.write(f"[{repo_name}](https://foobar)")
       
    @staticmethod
    def render_sidebar(repo_list):
        """
        Render a list of repositories to the sidebar

        Args:
            repo_list (RepoIndex): A RepoIndex object (dict, see repositories.json).
        """
        for repo_id in repo_list.data:
            repo = repo_list.data[repo_id]
            repo_name = repo["name"]
            repo_id = repo["id"]
            st.sidebar.write(f"[{repo_name}](/{REPO_URL_SLUG}?{REPO_URL_QUERY_TARGET}={repo_id})")

        