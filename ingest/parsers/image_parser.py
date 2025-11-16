import os
from llm.vision_embeddings import VisionEmbedder
from llm.vision_ui_parser import parse_ui_image

embedder = VisionEmbedder()


def parse_image(file_path: str) -> str:
    """Parse an image file and return a text description."""
    ui_json = parse_ui_image(file_path)
    return str(ui_json)


def parse_ui_image_for_ingestion(file_path: str):
    # Step 1: vector embedding
    vector = embedder.embed_image(file_path)

    # Step 2: structured UI understanding
    ui_json = parse_ui_image(file_path)

    return {
        "path": file_path,
        "vector": vector,
        "ui": ui_json
    }
