import streamlit as st
import structlog
from st_diff_viewer import diff_viewer
from src.constant import REPO_URL_QUERY_TARGET
from src.repository_index import RepoIndex
from src.git_repo import GitRepository
from src.repo import Repo
from src.helper import extract_file_path, disambiguate_file_path

log = structlog.get_logger()

target = None
if REPO_URL_QUERY_TARGET in st.query_params:
    target = st.query_params[REPO_URL_QUERY_TARGET]

repo_index = RepoIndex()

if target is None:
    st.header("Repositories:")
    repo_index.render()
else:
    # find the target repo
    repo = repo_index.get_repo_by_id(target)
    git_repo = GitRepository(target)

    # get the latest tag
    latest_tag = str(git_repo.get_lastest_tag())

   
    # view
    st.header(repo.name)
    # perform a git fetch
    if st.button("Git fetch"):
        for remote in git_repo.repo.remotes:
            log.debug(f"Fetching from {remote}")
            remote.fetch()

    latest_tags = [{"tag":str(item),"date": item.commit.committed_datetime} for item in git_repo.get_latest_tags(count=10)]
    col1, col2 = st.columns(2)
    col1.write(repo.git_remote)
    repo_notes = col1.text_area("Notes", key="repo_notes", value=repo.notes)
    notes_changed = st.session_state["repo_notes"] != repo.notes
    col1.button("Save notes", on_click=repo.set_note, args=[repo_notes], disabled=(not notes_changed))
    col2.table(latest_tags)

    compare_tag_new = st.selectbox(f"New tag, i.e. {latest_tag}", [str(item) for item in git_repo.get_latest_tags()], index=None)
    compare_tag_base = st.text_input(f"Base tag, defaults to last tested tag ({repo.last_tested_tag})", value=repo.last_tested_tag)
    if compare_tag_new is not None:
        st.button(f"Set {compare_tag_new} as fully tested", on_click=repo.set_last_tested, args=[compare_tag_new])


    # If the inputs are set, calculate diff
    if compare_tag_new is not None and len(compare_tag_new) > 0 and len(compare_tag_base) > 0:
        # get the php files being changed
        diff_files_filtered = git_repo.diff_tag_file_only(compare_tag_base, compare_tag_new, "*.php")

        st.markdown(f"Showing output of `git diff {compare_tag_base} {compare_tag_new} --stat -- *.php`")
        for index, changed_file in enumerate(diff_files_filtered):
            # Sometimes there are duplicate changed_file. Make sure the key is unique
            unique_key = f"{index}_{changed_file}"

            if st.button(changed_file, key=unique_key):
                # Show the changes here 

                # This approach didn't work well because there were no tool to render git-diff output
                # Calculate changes since last_tested_tag
                # git diff v30.0.4 v31.0.1rc2 -- apps/oauth2/**/*.php
                # filename = extract_file_path(changed_file)
                # log.debug(f"Calculating diff between {latest_tag} and {repo.last_tested_tag} for {filename}")
                # file_diff = git_repo.repo.git.execute(["git", "diff", "--color-words", "--no-index", latest_tag, repo.last_tested_tag, "--", filename])
                # log.debug("Calculating diff finished")
                # st.write(file_diff)

                # Get file content at new/old tag
                filename = extract_file_path(changed_file)

                # Sometimes gitpython returns ambiguous paths, i.e. .../routes/routesCalendarIntegrationController.php
                # We need to disambiguate them
                if ".../" in filename:
                    filename = disambiguate_file_path(repo.storage_path, filename).pop()

                try:
                    # if a file does not exist in the new tag, a KeyError will be raised
                    new_file = git_repo.get_file_content_at_tag(compare_tag_new, filename)
                except KeyError as e:
                    new_file = ''
                try:
                    # if a file does not exist in the old tag, a KeyError will be raised
                    old_file = git_repo.get_file_content_at_tag(compare_tag_base, filename)
                except KeyError as e:
                    old_file = ''
                diff_viewer(old_file, new_file, split_view=False)
