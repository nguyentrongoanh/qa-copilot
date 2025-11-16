from sentence_transformers import SentenceTransformer


class TextEmbedder:
    def __init__(self):
        # Use a model that outputs 768-dimensional vectors to match ViT embeddings
        self.model = SentenceTransformer("sentence-transformers/all-mpnet-base-v2")

    def embed(self, text: str):
        vec = self.model.encode(text)
        return vec.tolist()
