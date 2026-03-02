# Smart File Organizer

A Python CLI automation tool that organizes files into folders based on file type.


## Features

- Organizes files by extension (Images, Documents, Videos, Music, Archives, Programs)
- Automatically creates folders if they don't exist 
- Dry-run mode (preview before moving files)
- Duplicate-safe renaming (prevents overwriting)
- Logging system(organizer_log.txt)
- Skips hidden/system files(e.g., desktop.ini)
- Input validation for safer interaction
- Can organize multiple folders in one run


## File Categories

- Images: .jpg, .jpeg, .png, .gif, .bmp
- Documents: .pdf, .docx, .doc, .txt, .xlsx, .pptx
- Videos: .mp4, .mkv, .avi, .mov
- Music: .mp3, .wav, .flac
- Archives: .zip, .rar, .7z
- Programs: .exe, .msi
- Others: Any unrecognized file type


## How to Run

1. Make sure Python 3.x is installed
2. Open terminal or VS Code
3. Run the program:
      python file_organizer.py
4. Enter folder path
5. Choose:
        • y = Dry-run(preview only)
        • n = Move files


## How it works

- Scans files inside the selected folder 
- Matches file extension to category
- Creates category folders if needed
- Renames duplicates automically
- Logs moved files with timestamp
- Allows organizing another folder after completion 

## Example

1.
![Dry Run Sample](Screenshots/dryrun_sample.PNG)

![Dry Run Output](Screenshots/dryrun_output.PNG)

2.
![Moved Sample](Screenshots/moved_sample.PNG)

![Moved Output](Screenshots/moved_output.PNG)


## Technologies Used

- Python 3
- os
- shutil
- datetime


# Author

- John Melo Gonato
- https://github.com/Melo-dev24