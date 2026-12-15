import os
import shutil

# Directory to organize
directory = input("Enter folder path to organize: ")

# File categories and extensions
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp"],
    "Docs": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov", ".wmv"]
}

# Check whether directory exists
if not os.path.isdir(directory):
    print("Invalid directory path!")

else:
    # Read all files in the directory
    for filename in os.listdir(directory):

        file_path = os.path.join(directory, filename)

        # Skip folders
        if os.path.isfile(file_path):

            extension = os.path.splitext(filename)[1].lower()

            # Find matching category
            for folder, extensions in file_types.items():

                if extension in extensions:

                    # Create folder automatically
                    folder_path = os.path.join(directory, folder)
                    os.makedirs(folder_path, exist_ok=True)

                    # Move file into category folder
                    destination = os.path.join(folder_path, filename)

                    # Avoid overwriting existing files
                    if os.path.exists(destination):
                        print(f"Skipped duplicate: {filename}")
                    else:
                        shutil.move(file_path, destination)
                        print(f"Moved {filename} to {folder}")

                    break

    print("\nFile organization completed!")