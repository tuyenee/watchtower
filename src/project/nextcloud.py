class Rating:
    def __init__(self, score, reason):
        self.score = score
        self.reason = reason
        pass

class Nextcloud:
    """
    Class representing specialities of Nextcloud 
    """
    def __init__(self):
        pass

    AVAILABLE_TESTS = [
        "test_api_endpoint"
    ]

    def file_is_interesting(self, file_path, file_diff) -> Rating:
        """
        Checks whether a file change is security relevant (i.e. a Controller file)
        It loops through the methods in AVAILABLE_TESTS and return the highest rating

        Args:
        file_path: relative path to file
        file_diff: diff content of the file between two tags

        Returns: a Rating object with score and reason`
        """
        current_rating = Rating(0, "Not interesting")
        for method_name in self.AVAILABLE_TESTS:
            test_method = getattr(self, method_name)
            new_rating = test_method(file_path, file_diff)
            if new_rating.score > current_rating.score:
                current_rating = new_rating
        return current_rating
        pass

    @staticmethod
    def test_api_endpoint(file_path, file_diff) -> Rating:
        """
        Tests if the change introduces a new API endpoint
        """
        if "appinfo/routes.php" not in file_path:
            return None
        else:
            return Rating(10, "New API endpoint was added")
        pass