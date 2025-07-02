import os
import shutil
from typing import List

def find_node_modules_dirs(start_dir: str) -> List[str]:
    """
    Recursively find all node_modules directories under the given directory.

    Args:
        start_dir (str): The path to start searching from.

    Returns:
        List[str]: A list of absolute paths to node_modules directories.
    """
    found = []
    for root, dirs, _ in os.walk(start_dir):
        if 'node_modules' in dirs:
            found.append(os.path.join(root, 'node_modules'))
    return found

def delete_directories(dirs: List[str]) -> None:
    """
    Delete a list of directories.

    Args:
        dirs (List[str]): List of paths to directories to delete.
    """
    for directory in dirs:
        try:
            shutil.rmtree(directory)
            print(f"Deleted: {directory}")
        except Exception as e:
            print(f"Failed to delete {directory}: {e}")
