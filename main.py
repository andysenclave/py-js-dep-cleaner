import os
import sys
from cleaner import find_node_modules_dirs, delete_directories

def is_node_modules_dir(path: str) -> bool:
    """Check if the given path is itself a node_modules directory."""
    return os.path.basename(os.path.abspath(path)) == 'node_modules'

def main():
    if len(sys.argv) != 2:
        print("Usage: python main.py <directory>")
        return

    start_dir = os.path.abspath(sys.argv[1])

    if not os.path.isdir(start_dir):
        print(f"Invalid directory: {start_dir}")
        return

    if is_node_modules_dir(start_dir):
        print(f"The directory itself is a node_modules folder.")
        delete_directories([start_dir])
        return

    print(f"Searching for node_modules in {start_dir}...")
    dirs_to_delete = find_node_modules_dirs(start_dir)

    if not dirs_to_delete:
        print("No node_modules directories found.")
        return

    print(f"Found {len(dirs_to_delete)} node_modules directories.")
    delete_directories(dirs_to_delete)

if __name__ == "__main__":
    main()
