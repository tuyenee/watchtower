import streamlit as st
from src.repository_index import RepoIndex
from src.view.repo import RepoView
import structlog
import pandas as pd
import numpy as np

REPO_INDEX_FILE = "_data/repositories.json"
st.set_page_config(
    page_title="Hello",
    page_icon="👋",
)

log = structlog.get_logger()

# Read repository index -> render repo list to sidebar
repos = RepoIndex(REPO_INDEX_FILE)
repos.render_sidebar()

# Render repo view
RepoView.create_repo()
