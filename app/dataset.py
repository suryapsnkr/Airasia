from pathlib import Path


def load_documents(file_path: str):
    path = Path(file_path)

    with open(path, "r", encoding="utf-8") as f:
        content = f.read()

    docs = [doc.strip() for doc in content.split("\n\n") if doc.strip()]

    return docs