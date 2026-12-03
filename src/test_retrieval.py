
from src.retrieval.retriever import Retriever


def main():
    questions = [
        "O que é Clean Architecture?",
        "Como funciona o PostgreSQL?",
        "Como um sistema RAG utiliza embeddings?"
    ]

    retriever = Retriever()

    for question in questions:
        print(f"\nPergunta: {question}")

        results = retriever.search(question, top_k=2)

        for result in results:
            print(
                f"Chunk {result['chunk_index']} | "
                f"Distância: {result['distance']:.4f}"
            )


if __name__ == "__main__":
    main()
