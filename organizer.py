import os
import shutil

# Folder to organize
folder_path = r"C:\brave downloads"

# File type categories
file_types = {
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",

    ".pdf": "Documents",
    ".docx": "Documents",
    ".txt": "Documents",

    ".mp3": "Music",

    ".mp4": "Videos",

    ".eml": "Emails"
}

# Create unspecified folder
unspecified_folder = os.path.join(folder_path, "Unspecified")

if not os.path.exists(unspecified_folder):
    os.makedirs(unspecified_folder)

# Get all items in folder
files = os.listdir(folder_path)

# Process every item
for file in files:

    source_path = os.path.join(folder_path, file)

    # Skip folders
    if not os.path.isfile(source_path):
        continue

    # Get extension
    extension = os.path.splitext(file)[1].lower()

    # Decide target folder
    if extension in file_types:
        target_folder = file_types[extension]
    else:
        target_folder = "Unspecified"

    # Create target folder path
    target_folder_path = os.path.join(folder_path, target_folder)

    # Create folder if missing
    if not os.path.exists(target_folder_path):
        os.makedirs(target_folder_path)

    # Create destination path
    destination_path = os.path.join(target_folder_path, file)

    # Move file
    shutil.move(source_path, destination_path)

    print(f"Moved: {file} → {target_folder}")

print("Sorting completed.")