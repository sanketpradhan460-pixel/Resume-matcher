
import pymupdf
from pathlib import Path


def extract_text(file_path):

   
    file_path = Path(file_path).resolve()

    print("Checking file:", file_path)
    print("File exists:", file_path.exists())

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    extension = file_path.suffix.lower()

    if extension == ".pdf":

        text = ""

        with pymupdf.open(file_path) as doc:
            for page in doc:
                text += page.get_text() + "\n"

        return text

    elif extension == ".txt":

        with open(file_path, "r", encoding="utf-8", errors="replace") as file:
            return file.read()

    else:
        raise ValueError("Only PDF and TXT files are supported.")
