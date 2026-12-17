
import pymupdf
from pathlib import Path


def extract_text(file_path):

    file_path = Path(file_path).resolve()

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    extension = file_path.suffix.lower()

    if extension == ".pdf":

        text = ""

        try:
            with pymupdf.open(file_path) as doc:

                for page in doc:
                    text += page.get_text() + "\n"

        except Exception as error:
            raise ValueError(f"Unable to read PDF: {error}")

    elif extension == ".txt":

        try:
            with open(
                file_path,
                "r",
                encoding="utf-8",
                errors="replace"
            ) as file:
                text = file.read()

        except OSError as error:
            raise ValueError(f"Unable to read TXT file: {error}")

    else:
        raise ValueError("Only PDF and TXT files are supported.")

    if not text.strip():
        raise ValueError(
            "No readable text found. The PDF may be scanned or the file may be empty."
        )

    return text
