from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance, PointStruct
import hashlib

client = QdrantClient(path="vectorstore/qdrant_db")


def init_collection():
    client.recreate_collection(
        collection_name="ui_screens",
        vectors_config=VectorParams(size=768, distance=Distance.COSINE)
    )


def store_ui_embedding(filepath, vector, ui_json):
    # Ensure collection exists
    try:
        client.get_collection("ui_screens")
    except:
        init_collection()

    # Use consistent hash (md5) to generate ID from filepath
    file_id = int(hashlib.md5(filepath.encode()).hexdigest()[:16], 16)

    client.upsert(
        collection_name="ui_screens",
        points=[
            PointStruct(
                id=file_id,
                vector=vector,
                payload={
                    "path": filepath,
                    "ui_json": ui_json
                }
            )
        ]
    )


def search_ui(query_vector, limit=5):
    results = client.search(
        collection_name="ui_screens",
        query_vector=query_vector,
        limit=limit
    )
    return results
