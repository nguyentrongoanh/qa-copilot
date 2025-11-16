from transformers import ViTModel, ViTImageProcessor
from PIL import Image
import torch


class VisionEmbedder:
    def __init__(self):
        self.processor = ViTImageProcessor.from_pretrained(
            "google/vit-base-patch16-224-in21k"
        )
        self.model = ViTModel.from_pretrained(
            "google/vit-base-patch16-224-in21k"
        )

    def embed_image(self, image_path: str):
        img = Image.open(image_path).convert("RGB")
        inputs = self.processor(images=img, return_tensors="pt")

        with torch.no_grad():
            outputs = self.model(**inputs)

        # pooler_output is the embedding
        vector = outputs.pooler_output[0].numpy()

        return vector.tolist()
