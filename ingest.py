from __future__ import annotations
from pathlib import Path
from typing import List

from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain.schema import Document

from config import EMBEDDINGS_MODEL, PERSIST_DIR, COLLECTION_NAME

DATA_DIR = Path("data")


def load_plain_texts(dirpath: Path) -> List[Document]:
    docs: List[Document] = []
    for ext in ("*.txt", "*.md"):
        for fp in dirpath.rglob(ext):
            text = fp.read_text(encoding="utf-8", errors="ignore")
            docs.append(Document(page_content=text, metadata={"source": str(fp)}))
    return docs


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    raw_docs = load_plain_texts(DATA_DIR)
    if not raw_docs:
        raise SystemExit("Aucun document trouvé dans ./data. Ajoutez des .txt ou .md et relancez.")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=120,
        separators=["\n\n", "\n", " ", ""],
    )
    docs = splitter.split_documents(raw_docs)

    embeddings = OpenAIEmbeddings(model=EMBEDDINGS_MODEL)

    Chroma.from_documents(
        documents=docs,
        embedding=embeddings,
        persist_directory=PERSIST_DIR,
        collection_name=COLLECTION_NAME,
    )

    print(f"Ingestion terminée. {len(docs)} chunks indexés dans '{PERSIST_DIR}' (collection='{COLLECTION_NAME}').")


if __name__ == "__main__":
    main()
