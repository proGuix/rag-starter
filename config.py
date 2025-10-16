from __future__ import annotations
import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
EMBEDDINGS_MODEL = os.getenv("EMBEDDINGS_MODEL", "text-embedding-3-small")
PERSIST_DIR = os.getenv("PERSIST_DIR", "./chroma")
COLLECTION_NAME = os.getenv("COLLECTION_NAME", "docs")

if not OPENAI_API_KEY:
    raise RuntimeError("OPENAI_API_KEY manquante. Définissez-la dans .env ou l'environnement.")
