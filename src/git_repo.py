import git
import os
import structlog

log = structlog.get_logger()

REPO_BASE_PATH = "_data"

class GitRepository:
    """
    A class to manage a Git repository.

    Attributes:
        repo_path (str): Path to the repository.
        repo (git.Repo): GitPython Repo object.
    """

    def __init__(self, repo_path: str):
        """
        Initializes the repository object.

        Args:
            repo_path (str): Path to the Git repository.
        """
        repo_path = f"{REPO_BASE_PATH}/{repo_path}"
        log.debug(f"Initiating repo object {repo_path}")
        self.repo_path = repo_path
        if os.path.exists(os.path.join(repo_path, ".git")):
            self.repo = git.Repo(repo_path)            
        else:
            self.repo = None
            log.error("⚠️ Repository not found. Initialize it first.")

    def get_file_content_at_tag(self, tag_name: str, file_path: str) -> str:
        """
        Retrieve the content of a file at a specific Git tag.

        Args:
            repo_path (str): Path to the Git repository.
            tag_name (str): Name of the Git tag (e.g., 'v1.0.0').
            file_path (str): Path to the file within the repository.

        Returns:
            str: The content of the file at the specified tag.
        """
        tag_commit = self.repo.tags[tag_name].commit
        blob = tag_commit.tree / file_path
        return blob.data_stream.read().decode('utf-8')
    
    def get_latest_tags(self, count=20):
        """
        Returns the latest tags of the git repo (amount specified by count)

        Returns an array of gitpython tag objects
        """
        # get the latest tags
        all_tags = sorted(self.repo.tags, key=lambda t: t.commit.committed_datetime, reverse=True)
        n_latest_tag = all_tags[:count]
        return n_latest_tag

    def get_lastest_tag(self): 
        """
        Returns the latest tag of the git repo

        Returns gitpython tag object
        """    
        latest_tag = self.get_latest_tags(1)
        return latest_tag[0]
    
    def diff_tag_file_only(self, tag_a: str, tag_b: str, filter:str="*.php") -> list:
        """
        Returns a list of files being changed between tags
        `git diff --stats $tag_a $tag_b --stat -- $filter`, 
        i.e. `git diff v9.0 v8.0 --stat -- *.php

        Args:
        tag_a, tag_b (str): tags to be compared
        filter (str): define a pattern for interesting files

        Returns: list of "filenames and change stats"
        """
        log.debug(f"Calculating diff between {tag_a} and {tag_b}")
        diff = self.repo.git.execute(["git", "diff", tag_a, tag_b, "--stat", "--", filter])
        log.debug("Calculating diff finished")
        diff_files = diff.splitlines()
        diff_files_filtered = [line for line in diff_files if "|" in line]
        return diff_files_filtered
    
    ###

    def init_repo(self):
        """Initializes a new Git repository."""
        if not os.path.exists(self.repo_path):
            os.makedirs(self.repo_path)
        self.repo = git.Repo.init(self.repo_path)
        print("✅ Repository initialized.")

    def clone_repo(self, url: str):
        """Clones a remote repository."""
        self.repo = git.Repo.clone_from(url, self.repo_path)
        print(f"✅ Repository cloned from {url}.")

    def add(self, file_pattern: str = "."):
        """Stages changes (default: all files)."""
        self.repo.index.add([file_pattern])
        print(f"✅ Added {file_pattern} to staging.")

    def commit(self, message: str):
        """Commits staged changes with a message."""
        self.repo.index.commit(message)
        print(f"✅ Commit created: '{message}'")

    def push(self, remote_name="origin", branch="main"):
        """Pushes committed changes to the remote repository."""
        self.repo.remote(remote_name).push(branch)
        print(f"✅ Pushed changes to {remote_name}/{branch}")

    def pull(self, remote_name="origin", branch="main"):
        """Pulls the latest changes from the remote repository."""
        self.repo.remote(remote_name).pull(branch)
        print(f"✅ Pulled latest changes from {remote_name}/{branch}")

    def status(self):
        """Returns the status of the repository."""
        return self.repo.git.status()

    def checkout(self, branch_name: str):
        """Switches to a different branch."""
        self.repo.git.checkout(branch_name)
        print(f"✅ Switched to branch {branch_name}")

    def create_branch(self, branch_name: str):
        """Creates a new branch and switches to it."""
        self.repo.git.branch(branch_name)
        self.repo.git.checkout(branch_name)
        print(f"✅ Created and switched to branch {branch_name}")

    def log(self, num_commits: int = 5):
        """Prints the last few commits."""
        log_output = self.repo.git.log(f"-{num_commits}", "--oneline")
        print("📝 Commit History:\n", log_output)

