import unittest
from unittest.mock import patch, MagicMock
import cleaner

class TestCleaner(unittest.TestCase):

    @patch("os.walk")
    def test_find_node_modules_dirs(self, mock_walk):
        mock_walk.return_value = [
            ("/project", ["src", "node_modules"], []),
            ("/project/src", [], [])
        ]
        result = cleaner.find_node_modules_dirs("/project")
        self.assertEqual(result, ["/project/node_modules"])

    @patch("shutil.rmtree")
    def test_delete_directories_success(self, mock_rmtree):
        dirs = ["/some/path/node_modules"]
        cleaner.delete_directories(dirs)
        mock_rmtree.assert_called_once_with("/some/path/node_modules")

    @patch("shutil.rmtree", side_effect=Exception("Permission denied"))
    def test_delete_directories_failure(self, mock_rmtree):
        dirs = ["/some/path/node_modules"]
        with self.assertLogs(level='INFO') as log:
            cleaner.delete_directories(dirs)
        mock_rmtree.assert_called_once()
