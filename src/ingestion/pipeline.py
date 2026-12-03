
from pathlib import Path

from src.ingestion.loader import load_document
from src.ingestion.chunker import split_into_chunks
from src.embeddings.embedder import generate_embedding
from src.database.document_repository import DocumentRepository


class IngestionPipeline:

    def __init__(self):
        self.repository = DocumentRepository()

    def ingest(self, file_path: str) -> int:
        path = Path(file_path)

        # 1. Carregar documento
        text = load_document(file_path)

        # 2. Dividir em chunks
        chunks = split_into_chunks(
            text,
            chunk_size=500,
            overlap=100
        )

        # 3. Gerar embeddings
        processed_chunks = []

        for index, chunk in enumerate(chunks):
            embedding = generate_embedding(chunk)

            processed_chunks.append({
                "content": chunk,
                "chunk_index": index,
                "embedding": embedding,
                "metadata": {
                    "source": path.name
                }
            })

        # 4. Persistir documento
        document_id = self.repository.save_document(path.name)

        # 5. Persistir chunks
        self.repository.save_chunks(
            document_id,
            processed_chunks
        )

        return document_id
