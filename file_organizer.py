import os
import shutil
from datetime import datetime

# Dictionary that tells where each file type should go
FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Music": [".mp3", ".wav", ".flac"],
    "Archives": [".zip", ".rar", ".7z"],
    "Programs": [".exe", ".msi"]
}

# Create folder if it does not already exist


def create_folder(folder_path):
    """Create folder if it doesn't exist"""
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)


# Rename file automatically if a file with same name exists
def get_new_filename(file_path):
    """Auto rename file if duplicate exists"""
    # Split file name and extension
    base, ext = os.path.splitext(
        file_path)
    counter = 1
    new_file = file_path

    # Keep changing name until it does not exist
    while os.path.exists(new_file):
        new_file = f"{base} ({counter}){ext}"
        counter += 1

    return new_file


# Save actions into organizer_log.txt
def log_action(message):
    """Log operations to organizer_log.txt"""
    with open("organizer_log.txt", "a") as log_file:
        # Add current date and time
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_file.write(f"[{timestamp}] {message}\n")


# Main function that organizes files
def organize_files(folder_path, dry_run=True):

    # Check if folder exists
    if not os.path.exists(folder_path):
        print("Folder does not exist. ")
        return

    files_moved = 0

    # Go through each file in the folder
    for file_name in os.listdir(folder_path):

        file_path = os.path.join(folder_path, file_name)

        # Skip folders
        if os.path.isdir(file_path):
            continue

        # Skip hidden files and system file
        if file_name.startswith(".") or file_name.lower() == "desktop.ini":
            continue

        # Get file extension
        _, ext = os.path.splitext(file_name)
        ext = ext.lower()
        moved = False

        # Check which category the file belongs to
        for category, extensions in FILE_CATEGORIES.items():
            if ext in extensions:
                dest_folder = os.path.join(folder_path, category)

                # Create category folder
                create_folder(dest_folder)

                new_path = os.path.join(dest_folder, file_name)
                new_path = get_new_filename(new_path)

                if dry_run:
                    # Only show what would happen
                    print(f"[DRY RUN] {file_name} → {category}")
                else:
                    # Move the file
                    shutil.move(file_path, new_path)

                    print(f"{file_name} → {category}")
                    log_action(f"{file_name} moved to {category}")

                files_moved += 1
                moved = True
                break  # Stop checking other categories

        # If file doesn't match any category
        if not moved:
            dest_folder = os.path.join(folder_path, "Others")
            create_folder(dest_folder)

            new_path = os.path.join(dest_folder, file_name)
            new_path = get_new_filename(new_path)

            if dry_run:
                print(f"[DRY RUN] {file_name} → Others")
            else:
                shutil.move(file_path, new_path)
                print(f"{file_name} → Others")
                log_action(f"{file_name} moved to Others")
            files_moved += 1

    print(f"\nDone! {files_moved} files processed.")


# Main program
def main():
    print("=== Smart File Organizer ===")

    while True:
        folder = input("\nEnter folder path to organize: ").strip()

        # Ask if dry run should be enabled
        while True:
            dry_input = input("Enable dry-run mode? (y/n): ").strip().lower()
            if dry_input in ("y", "n"):
                dry_run = dry_input == "y"
                break
            else:
                print("Invalid input. Please enter 'y' or 'n'.")

        # Organize files
        organize_files(folder, dry_run=dry_run)

        if dry_run:
            print("\nDry-run complete. No files were moved.")
        else:
            print("\nFiles organized successfully!"
                  " See organizer_log.txt for details.")

        # Ask if user wants to repeat
        while True:
            repeat = input(
                "\nDo you want to organize "
                "another folder? (y/n): ").strip().lower()
            if repeat in ("y", "n"):
                break
            else:
                print("Invalid input. Please enter 'y' or 'n'.")

        if repeat == "n":
            print("\nExiting Smart File Organizer. Goodbye!")
            break


# Run the program
if __name__ == "__main__":
    main()
