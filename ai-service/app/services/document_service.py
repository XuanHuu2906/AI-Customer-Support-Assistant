from pathlib import Path
from pypdf import PdfReader

def load_pdf(path: str) -> str:

    reader = PdfReader(path)

    text = ""

    for page in reader.pages:
        text += page.extract_text()

    return text


def load_text(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def load_document(path: str):

    extension = Path(path).suffix.lower()

    if extension == ".txt":

        return load_text(path)

    elif extension == ".pdf":

        return load_pdf(path)

    else:

        raise ValueError("Unsupported file")

print(load_document("documents/machine_learning.txt"))

print(load_document("documents/machine_learning_sample.pdf"))