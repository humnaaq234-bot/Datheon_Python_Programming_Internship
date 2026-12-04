import os
import shutil

def organize_files(folder_path, dry_run=True):

    extension_map = {
        ".pdf": "Documents",
        ".docx": "Documents",
        ".txt": "Documents",
        ".jpg": "Images",
        ".jpeg": "Images",
        ".png": "Images",
        ".gif": "Images",
        ".mp4": "Videos",
        ".mkv": "Videos",
        ".avi": "Videos",
        ".zip": "Archives",
        ".rar": "Archives",
        ".7z": "Archives",
        ".py": "Code",
        ".cpp": "Code",
        ".c": "Code",
        ".html": "Code",
        ".css": "Code"
    }

    moved = 0
    skipped = 0
    errors = 0

    print("\nFILE ORGANIZER STARTED")

    try:
        with os.scandir(folder_path) as entries:

            for entry in entries:

                if not entry.is_file():
                    continue

                try:
                    extension = os.path.splitext(entry.name)[1].lower()

                    if extension not in extension_map:
                        skipped += 1
                        print("Skipped:", entry.name)
                        continue

                    category = extension_map[extension]

                    destination_folder = os.path.join(
                        folder_path, category
                    )

                    name, ext = os.path.splitext(entry.name)
                    destination = os.path.join(
                        destination_folder, entry.name
                    )

                    counter = 1

                    while os.path.exists(destination):
                        new_name = f"{name}_{counter}{ext}"
                        destination = os.path.join(
                            destination_folder, new_name
                        )
                        counter += 1

                    if dry_run:
                        print(
                            "[PREVIEW]",
                            entry.name,
                            "->",
                            category
                        )

                    else:
                        os.makedirs(
                            destination_folder,
                            exist_ok=True
                        )

                        shutil.move(entry.path, destination)

                        moved += 1
                        print("Moved:", entry.name)

                except (PermissionError, OSError) as e:
                    errors += 1
                    print("Error:", entry.name, e)

    except (FileNotFoundError, PermissionError, OSError) as e:
        print("Folder Error:", e)
        return

    print("\n========== SUMMARY ==========")
    print("Files Relocated:", moved)
    print("Files Skipped:", skipped)
    print("Errors:", errors)

    if dry_run:
        print("DRY RUN: No files were moved.")
    else:
        print("Organization Completed!")


if __name__ == "__main__":

    base_dir = os.path.dirname(os.path.abspath(__file__))
    folder = os.path.join(base_dir, "test_files")

    choice = input(
        "Do you want to move files? (yes/no): "
    )

    if choice.lower() == "yes":
        organize_files(folder, dry_run=False)
    else:
        organize_files(folder, dry_run=True)