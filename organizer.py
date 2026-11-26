import os
import shutil

CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx"],
    "Archives": [".zip", ".rar", ".7z"],
}


def get_category(extension):
    ext = extension.lower()
    for category, extensions in CATEGORIES.items():
        if ext in extensions:
            return category
    return "Other"


def organize_folder(folder_path):
    if not os.path.exists(folder_path):
        print("Folder not found:", folder_path)
        return

    moved_count = 0

    for filename in os.listdir(folder_path):
        full_path = os.path.join(folder_path, filename)
        if os.path.isfile(full_path):
            _, ext = os.path.splitext(filename)
            category = get_category(ext)

            target_dir = os.path.join(folder_path, category)
            os.makedirs(target_dir, exist_ok=True)

            shutil.move(full_path, os.path.join(target_dir, filename))
            print(f"Moved {filename} -> {category}/")
            moved_count += 1

    print(f"Done. Moved {moved_count} files.")


if __name__ == "__main__":
    path = input("Enter folder path to organize: ").strip()
    organize_folder(path)