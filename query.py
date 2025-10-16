from __future__ import annotations
import argparse
from typing import List

from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from config import OPENAI_MODEL, EMBEDDINGS_MODEL, PERSIST_DIR, COLLECTION_NAME


def format_docs(docs) -> str:
    parts: List[str] = []
    for d in docs:
        parts.append(d.page_content)
    return "\n\n---\n\n".join(parts)


PROMPT = ChatPromptTemplate.from_messages([
    ("system", "Tu es un assistant utile. Réponds en français, de manière concise. Si la réponse n'est pas dans le contexte, dis-le explicitement."),
    ("user", "Question: {question}\n\nContexte:\n{context}\n\nRéponse:")
])


def build_chain():
    embeddings = OpenAIEmbeddings(model=EMBEDDINGS_MODEL)
    vectordb = Chroma(
        embedding_function=embeddings,
        persist_directory=PERSIST_DIR,
        collection_name=COLLECTION_NAME,
    )
    retriever = vectordb.as_retriever(search_kwargs={"k": 4})

    llm = ChatOpenAI(model=OPENAI_MODEL, temperature=0)
    chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | PROMPT
        | llm
        | StrOutputParser()
    )
    return chain, retriever


def main():
    parser = argparse.ArgumentParser(description="Poser une question au RAG")
    parser.add_argument("question", type=str, help="Votre question")
    args = parser.parse_args()

    chain, retriever = build_chain()

    answer = chain.invoke(args.question)

    docs = retriever.invoke(args.question)
    sources = sorted({d.metadata.get("source", "?") for d in docs})

    print("\n=== RÉPONSE ===\n")
    print(answer)
    print("\n=== SOURCES ===")
    for s in sources:
        print("-", s)


if __name__ == "__main__":
    main()
