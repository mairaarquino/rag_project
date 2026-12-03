
from src.ingestion.loader import load_document
from src.ingestion.chunker import split_into_chunks
from src.embeddings.embedder import generate_embedding


# 1. Carregar documento
text = load_document("documents/sample.txt")

print("Documento carregado:")
print(text[:200])


# 2. Dividir em chunks
chunks = split_into_chunks(
    text,
    chunk_size=500,
    overlap=100
)

print(f"\nQuantidade de chunks: {len(chunks)}")


# 3. Gerar embedding
embedding = generate_embedding(chunks[0])

print(f"\nDimensão do embedding: {len(embedding)}")
print(f"Primeiros valores: {embedding[:5]}")
