# RAG Python Starter (LangChain + OpenAI + Chroma)

Un mini-projet prêt à l'emploi pour mettre en place un **RAG** très simple avec **LangChain**, **OpenAI** et **ChromaDB**.

## Prérequis
- Python 3.9+
- Clé API OpenAI

## Installation
```bash
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
cp .env-template .env   # puis éditez .env afin d'y placer votre clef OPENAI_API_KEY
```

## Ingestion
```bash
python ingest.py
```

## Question (inférence)
```bash
python query.py "Quels événements webhook sont disponibles ?"
python query.py "Quels mécanismes d'authentification sont supportés ?"
python query.py "Quelles sont les limites d'upload ?"
```

## Avec Docker
```bash
docker-compose build
docker-compose run --rm rag-ingest
docker-compose run --rm rag-query "Quels événements webhook sont disponibles ?"
docker-compose run --rm rag-query "Quels événements webhook sont disponibles ?"
docker-compose run --rm rag-query "Quelles sont les limites d'upload ?"
```
