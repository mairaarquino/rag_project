
from src.database.connection import get_connection
from src.embeddings.embedder import generate_embedding


class Retriever:

    def search(
        self,
        question: str,
        top_k: int = 3
    ) -> list[dict]:

        query_embedding = generate_embedding(question)

        sql = """
            SELECT
                dc.id,
                dc.document_id,
                dc.content,
                dc.chunk_index,
                dc.embedding <=> %s::vector AS distance
            FROM document_chunks dc
            ORDER BY dc.embedding <=> %s::vector
            LIMIT %s;
        """

        embedding_string = str(query_embedding)

        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    sql,
                    (
                        embedding_string,
                        embedding_string,
                        top_k
                    )
                )

                rows = cursor.fetchall()

        return [
            {
                "chunk_id": row[0],
                "document_id": row[1],
                "content": row[2],
                "chunk_index": row[3],
                "distance": float(row[4])
            }
            for row in rows
        ]
