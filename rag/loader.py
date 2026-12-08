from pathlib import Path
from pypdf import PdfReader

BASE_DIR = Path(__file__).resolve().parent.parent
DOCUMENT_DIR = BASE_DIR / "data" / "documents"


def load_documents():
    documents = []

    for file_path in sorted(DOCUMENT_DIR.iterdir()):

        if file_path.suffix.lower() == ".txt":
            text = file_path.read_text(encoding="utf-8")

            documents.append({
                "source": file_path.name,
                "page": None,
                "content": text
            })

        elif file_path.suffix.lower() == ".pdf":
            reader = PdfReader(file_path)

            for page_number, page in enumerate(reader.pages, start=1):
                text = page.extract_text() or ""

                if text.strip():
                    documents.append({
                        "source": file_path.name,
                        "page": page_number,
                        "content": text
                    })

    return documents


if __name__ == "__main__":
    documents = load_documents()

    print(f"Total unit dokumen: {len(documents)}")

    for document in documents:
        print("\nSumber:", document["source"])
        print("Jumlah karakter:", len(document["content"]))
        print("Preview:", document["content"][:100])
