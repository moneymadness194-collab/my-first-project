
import os
import shutil

# Base path
base_path = "C:\\"

# Folders to sort
folder_names = [
    "DOCUMENTS PRAJ",
    "brave downloads"
]

# File type mappings
file_types = {
    ".pdf": "documents",
    ".png": "images",
    ".jpg": "images",
    ".txt": "notes",
    ".eml": "emails",
    ".mp3": "music",
    ".mp4": "videos"
}


def file_sorter(folder_path):

    # Create path for unknown files
    unspecified_folder = os.path.join(folder_path, "unspecified")

    if not os.path.exists(unspecified_folder):
        os.makedirs(unspecified_folder)

    files = os.listdir(folder_path)

    for file in files:

        source_path = os.path.join(folder_path, file)

        # Skip folders, only process files
        if not os.path.isfile(source_path):
            continue

        extension = os.path.splitext(file)[1].lower()

        # Determine destination folder
        if extension in file_types:
            target_folder = file_types[extension]
        else:
            target_folder = "unspecified"

        target_folder_path = os.path.join(folder_path, target_folder)

        # Create destination folder if needed
        if not os.path.exists(target_folder_path):
            os.makedirs(target_folder_path)

        destination_path = os.path.join(target_folder_path, file)

        shutil.move(source_path, destination_path)

        print(f"Moved {file} -> {target_folder}")

    print(f"Sorting completed for: {folder_path}")


# Process all folders
for folder_name in folder_names:
    folder_path = os.path.join(base_path, folder_name)
    file_sorter(folder_path)

