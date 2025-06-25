def extract_file_path(diff_stat_line: str) -> str:
    """
    Extracts the file path from a single line of git diff --stat output.

    Args:
        diff_stat_line (str): A line from `git diff --stat` output.

    Returns:
        str: The extracted file path (before the stats).
    """
    return diff_stat_line.split('|')[0].strip()