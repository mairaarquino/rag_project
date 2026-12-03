
from src.ingestion.pipeline import IngestionPipeline


def main():
    pipeline = IngestionPipeline()

    document_id = pipeline.ingest(
        "documents/sample.txt"
    )

    print(f"Documento persistido com ID: {document_id}")


if __name__ == "__main__":
    main()
