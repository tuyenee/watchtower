class FileHandler:
    """
    A utility class for reading and updating text files.
    """

    def __init__(self, filepath: str):
        """
        Initialize the FileHandler with the path to the file.

        Args:
            filepath (str): The path to the file to read or update.
        """
        self.filepath = filepath

    def read(self) -> str:
        """
        Reads the entire content of the file.

        Returns:
            str: The content of the file.
        """
        with open(self.filepath, 'r', encoding='utf-8') as f:
            return f.read()
        # The with statement handles closing the file, even if an error occurs

    def update(self, content: str) -> None:
        """
        Overwrites the file with the new content.

        Args:
            content (str): The new content to write to the file.
        """
        with open(self.filepath, 'w', encoding='utf-8') as f:
            f.write(content)

    def append(self, content: str) -> None:
        """
        Appends content to the end of the file.

        Args:
            content (str): The content to append.
        """
        with open(self.filepath, 'a', encoding='utf-8') as f:
            f.write(content)