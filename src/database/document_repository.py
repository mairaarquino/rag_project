
from psycopg.types.json import Jsonb

from src.database.connection import get_connection


class DocumentRepository:

    def save_document(self, filename: str) -> int:
        query = """
            INSERT INTO documents (filename)
            VALUES (%s)
            RETURNING id;
        """

        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(query, (filename,))
                document_id = cursor.fetchone()[0]

        return document_id

    def save_chunks(
        self,
        document_id: int,
        chunks: list[dict]
    ) -> None:

        query = """
            INSERT INTO document_chunks (
                document_id,
                content,
                chunk_index,
                embedding,
                metadata
            )
            VALUES (
                %s,
                %s,
                %s,
                %s,
                %s
            );
        """

        with get_connection() as connection:
            with connection.cursor() as cursor:
                for chunk in chunks:
                    cursor.execute(
                        query,
                        (
                            document_id,
                            chunk["content"],
                            chunk["chunk_index"],
                            str(chunk["embedding"]),
                            Jsonb(chunk.get("metadata", {}))
                        )
                    )
