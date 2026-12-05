
import os
import shutil

folder_path = "test_files"

if not os.path.exists(folder_path):
    print("Source folder does not exist!")
    exit()

files = os.listdir(folder_path)

if not files:
    print("No files found to organize.")
    exit()

os.makedirs("PDFs", exist_ok=True)
os.makedirs("Images", exist_ok=True)
os.makedirs("Text", exist_ok=True)
os.makedirs("Others", exist_ok=True)

def get_unique_path(destination):
    filename, extension = os.path.splitext(destination)
    counter = 1

    while os.path.exists(destination):
        destination = f"{filename}_{counter}{extension}"
        counter += 1

    return destination


for file in files:
    print(file)

    extension = os.path.splitext(file)[1].lower()

    if extension == ".pdf":
        print("PDF file detected:", file)
        shutil.move(
            os.path.join(folder_path, file),
            get_unique_path(os.path.join("PDFs", file))
        )

    elif extension in [".jpg", ".jpeg", ".png"]:
        print("Image file detected:", file)
        shutil.move(
            os.path.join(folder_path, file),
            get_unique_path(os.path.join("Images", file))
        )

    elif extension == ".txt":
        print("Text file detected:", file)
        shutil.move(
            os.path.join(folder_path, file),
            get_unique_path(os.path.join("Text", file))
        )

    else:
        print("Other file detected:", file)
        shutil.move(
            os.path.join(folder_path, file),
            get_unique_path(os.path.join("Others", file))
        )
