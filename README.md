# Python File Organizer

A Python automation tool that organizes files into folders based on their file extensions.

## Features

- Automatically organizes PDF files.
- Organizes JPG, JPEG, and PNG images.
- Organizes TXT files.
- Moves unsupported file types into Others.
- Automatically creates destination folders.
- Prevents duplicate filenames from overwriting existing files.
- Handles missing and empty source folders.

## Technologies Used

- Python 3
- os module
- shutil module

## Project Structure

```text
AI-Automation/
├── file_organizer.py
├── test_files/
├── PDFs/
├── Images/
├── Text/
├── Others/
├── .gitignore
└── README.md
```

## How to Run

1. Clone this repository.
2. Create a folder named `test_files`.
3. Add files to `test_files`.
4. Run:

```bash
python file_organizer.py
```

## Learning Goals

Built to practice Python file handling, directory management, automation, and exception prevention.