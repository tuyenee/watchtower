import glob
import os
import structlog

log = structlog.get_logger()

def extract_file_path(diff_stat_line: str) -> str:
    """
    Extracts the file path from a single line of git diff --stat output.

    Args:
        diff_stat_line (str): A line from `git diff --stat` output.

    Returns:
        str: The extracted file path (before the stats).
    """
    return diff_stat_line.split('|')[0].strip()

def disambiguate_file_path(context_path, ambiguous_path):
    """
    Sometimes GitPython diff returns ambiguous file paths, i.e. .../routes/routesCalendarIntegrationController.php
    This function disambiguate them

    Args:
        context_path (str): Relative path to the repo directory
        ambiguous_path (str): Path returned by GitPython diff (containing "...")

    Returns
        list: list of files under context_path that match the ambiguous_path
    """

    ambiguous_path = ambiguous_path.replace(".../", "**/")

    log.debug(f"Disambiguating {ambiguous_path}, context: {context_path}")

    # Save current dir
    cwd = os.getcwd()

    try:
        os.chdir(context_path)
        matches = glob.glob(ambiguous_path, recursive=True)
    except Exception as e:
        matches = []
    finally:
        os.chdir(cwd)  # Restore original dir
        return matches
