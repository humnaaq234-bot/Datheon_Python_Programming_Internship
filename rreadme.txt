Automated File Organizer & Cleanup Utility

Project Overview

This project is a Python-based automated file organizer that organizes files into different folders according to their file extensions.

It helps keep directories clean and organized by automatically moving files into their respective categories.

Features

* Automatically detects file extensions.
* Creates category folders automatically.
* Organizes files into different folders.
* Uses os.scandir() to scan files.
* Uses shutil.move() to move files.
* Handles duplicate filenames.
* Handles permission errors and file conflicts.
* Provides Dry Run mode for preview.
* Displays an execution summary.

Folder Categories

File Type	Destination Folder
PDF, DOCX, TXT	Documents
JPG, JPEG, PNG, GIF	Images
MP4, MKV, AVI	Videos
ZIP, RAR, 7Z	Archives
PY, CPP, C, HTML, CSS	Code

Technologies Used

* Python
* OS Module
* Shutil Module

Project Structure

fileorganizer/
│
├── organizer.py
├── README.md
│
└── test_files/
    ├── Documents/
    ├── Images/
    ├── Videos/
    ├── Archives/
    └── Code/

How to Run

1. Clone or download the repository.
2. Open the project in VS Code.
3. Open the terminal.
4. Run the following command:

python organizer.py

5. Enter no to preview file organization.
6. Enter yes to organize and move files.

Execution Results

The program was successfully tested with 6 sample files.

* Files Relocated: 6
* Files Skipped: 0
* Errors: 0

Status: Successfully Completed

Author

Python File Organizer Project