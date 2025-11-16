import glob
from ingest.ingest import load_file
import typer

app = typer.Typer()


@app.command()
def ingest_docs():
    """
    Load and print text from all files in docs/ (for testing).
    """
    files = glob.glob("docs/*")

    for f in files:
        print(f"\n--- Loading {f} ---")
        text = load_file(f)
        print(text[:500])  # print first 500 chars


@app.command()
def ingest_ui():
    """
    Ingest all PNG/JPG images from docs/ui/ as UI screens.
    """
    from ingest.parsers.image_parser import parse_ui_image_for_ingestion
    from vectorstore.store import store_ui_embedding

    import glob

    files = glob.glob("docs/ui/*")

    for f in files:
        print(f"Processing {f}...")
        data = parse_ui_image_for_ingestion(f)
        store_ui_embedding(f, data["vector"], data["ui"])
        print("Stored!")


@app.command()
def search_ui(query: str, limit: int = 5):
    """
    Search for UI screens based on a natural language query.
    """
    from llm.text_embedding import TextEmbedder
    from vectorstore.store import search_ui

    embedder = TextEmbedder()
    qvec = embedder.embed(query)

    results = search_ui(qvec, limit)

    print(f"\nTop {limit} results for: '{query}'\n")

    for r in results:
        print("-----")
        print(f"Score: {r.score}")
        print(f"Path: {r.payload.get('path')}")
        print("UI JSON:")
        print(r.payload.get("ui_json"))
        print("-----\n")


@app.command()
def clear_db():
    """
    Clear the vector database by recreating the collection.
    """
    from vectorstore.store import init_collection

    init_collection()
    print("Database cleared successfully!")


if __name__ == "__main__":
    app()

