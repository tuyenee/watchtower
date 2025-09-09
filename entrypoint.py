import streamlit as st
from src.repository_index import RepoIndex
from src.view.repo import RepoView
import structlog

st.set_page_config(
    page_title="Hello",
    page_icon="👋",
)

log = structlog.get_logger()

# Read repository index -> render repo list to sidebar
repos = RepoIndex()
repos.render_sidebar()

# Render repo view
RepoView.create_repo()
