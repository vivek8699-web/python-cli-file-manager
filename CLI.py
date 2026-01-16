from pathlib import Path
from typing import Optional

BASE_DIR = Path.cwd()


class FileManager:
    def __init__(self,base_dir: Path):
        self.base_dir = base_dir

    
    def _get_file_path(self,name:str) -> Path:
        return self.base_dir/name
    
    def list_files(self) -> None:
        files = [f for f in self.base_dir.iterdir() if f.is_file()]

        if not files:
            print("\nNo files found. ")
            return
        
        print("\n--- Files ---")
        for idx, file in enumerate(files,start=1):
            print(f"{idx}.{file.name}")


    def create_file(self) -> None:
        self.list_files()
        name = input("\nEnter file name to create: ").strip()

        if not name:
            print("Invalid file name")
            return
        
        file_path = self._get_file_path(name)

        if file_path.exists():
            print("File already exists.")
            return
        
        content = input("Enter the file content")

        file_path.write_text(content)
        print("File created successfully.")

    def read_file(self)->None:
        self.list_files()

        name = input("\nEnter file name to read: ").strip()
        file_path = self._get_file_path(name)

        if not file_path.exists() or not file_path.is_file():
            print("File does not exists.")
            return
        
        print("\n---- File content----")
        print(file_path.read_text())

    def update_file(self) -> None:
        self.list_files()
        name = input("\nEnter file name to read: ").strip()
        file_path = self._get_file_path(name)

        if not file_path.exists():
            print("File does not exists")
            return
        
        print("\n1. Rename file")
        print("2. Overwrite content")
        print("3. Append content")

        try:
            choice = int(input("choose option: "))
        except ValueError:
            print("Invalid choice.")
            return
        
        if choice == 1:
            new_name = input("Enter the new file name: ").strip()
            if not new_name:
                print("Invalid name.")
                return
            
            new_path = self._get_file_path(new_name)
            if new_path.exists():
                print("Target file already exists.")
                return
            
            file_path.rename(new_path)
            print("File renamed successfully")

        elif choice == 2:
            content = input("Enter new content: ")
            file_path.write_text(content)
            print("file overwritten successfully.")

        elif choice == 3:
            content = input("Enter content to append")
            file_path.write_text(
                file_path.read_text() + "\n" + content
            )
            print("Content appended successfully.")
        else:
            print("invalid option.")

    def delete_file(self) -> None:
        self.list_files()
        name = input('\nEnter file name to delete: ').strip()
        file_path = self._get_file_path(name)
        
        if not file_path.exists():
            print("File does not exists.")
            return
        
        confirm = input("Type 'YES' to confirm  deletion: ").strip().lower()
        if confirm != "yes":
            print("Deletion cancelled.")
            return
        file_path.unlink()
        print("file deleted successfully")


def main():
    manager = FileManager(BASE_DIR)

    while True:
        print("\n--- File Manager ---")
        print("1. Create file")
        print("2. Read file")
        print("3. Update file")
        print("4. Delete file")
        print("5. Exit")

        try:
            choice = int(input("Select option: "))
        except ValueError:
            print("Invalid input")
            continue

        if choice == 1:
            manager.create_file()
        elif choice == 2:
            manager.read_file()
        elif choice == 3:
            manager.update_file()
        elif choice == 4:
            manager.delete_file()
        elif choice == 5:
            print("Exiting....")
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()