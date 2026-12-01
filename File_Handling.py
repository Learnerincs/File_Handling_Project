
"""An integrated system of multiple operations related to file handling."""

import os
from pathlib import Path

# Path to the dedicated workspace folder
WORKSPACE = Path(__file__).resolve().parent / "workspace"


# Function to validate the filename
def get_path(name: str) -> Path:
    name = name.strip()

    if not name or name in (".", ".."):
        raise ValueError("Enter a valid filename.")

    if any(c in name for c in '/\\:*?"<>|') or name.endswith("."):
        raise ValueError("Enter a filename only, such as notes.txt.")

    if WORKSPACE.is_symlink():
        raise ValueError("Workspace cannot be a symbolic link.")

    p = WORKSPACE / name

    if p.is_symlink():
        raise ValueError("Symbolic links are not supported.")

    return p


# Function to display all files and folders
def read_file_and_folder() -> None:
    items = sorted(WORKSPACE.iterdir())

    print("\n--- Workspace ---")

    if not items:
        print("Workspace is empty.")

    for i, item in enumerate(items):
        print(f"{i + 1} : {item.name}")


# Function to create a new file
def createfile() -> None:
    try:
        read_file_and_folder()

        name = input("Enter the new filename: ")
        p = get_path(name)

        if p.exists():
            print("File already exists.")
            return

        data = input("Enter file content: ")

        with open(p, "x", encoding="utf-8") as fs:
            fs.write(data)

        print("File created successfully.")

    except (OSError, ValueError) as err:
        print(f"Error creating file: {err}")


# Function to read a file
def readfile() -> None:
    try:
        read_file_and_folder()

        name = input("Enter the filename to read: ")
        p = get_path(name)

        if p.is_file():
            with open(p, "r", encoding="utf-8") as fs:
                print("\n" + fs.read())

            print("File read successfully.")

        else:
            print("File does not exist or is not a regular file.")

    except (OSError, ValueError) as err:
        print(f"Error reading file: {err}")


# Function to update a file
def updatefile() -> None:
    try:
        read_file_and_folder()

        name = input("Enter the filename to update: ")
        p = get_path(name)

        if not p.is_file():
            print("File does not exist or is not a regular file.")
            return

        print("1. Rename the file")
        print("2. Overwrite file content")
        print("3. Append file content")

        res = input("Enter your choice: ").strip()

        # Renaming a file
        if res == "1":
            name2 = input("Enter the new filename: ")
            p2 = get_path(name2)

            if p2.exists():
                print("A file or folder with that name already exists.")

            else:
                p.rename(p2)
                print("File renamed successfully.")

        # Overwriting file content
        elif res == "2":
            data = input("Enter the replacement content: ")

            with open(p, "w", encoding="utf-8") as fs:
                fs.write(data)

            print("File updated successfully.")

        # Appending file content
        elif res == "3":
            data = input("Enter the content to append: ")

            with open(p, "a", encoding="utf-8") as fs:
                if p.stat().st_size > 0:
                    fs.write("\n")

                fs.write(data)

            print("Content appended successfully.")

        else:
            print("Invalid update choice.")

    except (OSError, ValueError) as err:
        print(f"Error updating file: {err}")


# Function to delete a file
def deletefile() -> None:
    try:
        read_file_and_folder()

        name = input("Enter the filename to delete: ")
        p = get_path(name)

        if p.is_file():
            confirm = input("Confirm deletion (y/n): ").strip().lower()

            if confirm == "y":
                os.remove(p)
                print("File deleted successfully.")

            else:
                print("Deletion cancelled.")

        else:
            print("File does not exist or is not a regular file.")

    except (OSError, ValueError) as err:
        print(f"Error deleting file: {err}")


# Main function
def main() -> None:
    try:
        if WORKSPACE.is_symlink():
            raise ValueError("Workspace cannot be a symbolic link.")

        WORKSPACE.mkdir(exist_ok=True)

        print(f"Workspace: {WORKSPACE}")

        while True:
            print("\n===== PYTHON FILE MANAGER =====")
            print("1. Create a file")
            print("2. Read a file")
            print("3. Update a file")
            print("4. Delete a file")
            print("5. Display all files")
            print("0. Exit")

            check = input("Enter your choice: ").strip()

            if check == "1":
                createfile()

            elif check == "2":
                readfile()

            elif check == "3":
                updatefile()

            elif check == "4":
                deletefile()

            elif check == "5":
                read_file_and_folder()

            elif check == "0":
                print("Program terminated successfully.")
                break

            else:
                print("Invalid choice. Please try again.")

    except (OSError, ValueError) as err:
        print(f"Workspace error: {err}")

    except (KeyboardInterrupt, EOFError):
        print("\nProgram terminated.")


# Entry point of the program
if __name__ == "__main__":
    main()
