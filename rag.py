import json

import faiss
from sentence_transformers import SentenceTransformer

import config


class Retriever:
    def __init__(self):
        self.index = faiss.read_index(str(config.INDEX_PATH))
        with open(config.CHUNKS_PATH, encoding="utf-8") as f:
            self.chunks = json.load(f)
        if self.index.ntotal != len(self.chunks):
            raise ValueError("index.faiss and chunks.json do not match. Rebuild both.")
        self.model = SentenceTransformer(config.EMBEDDING_MODEL)

    def search(self, question):
        query = self.model.encode(
            [question], normalize_embeddings=True, convert_to_numpy=True
        ).astype("float32")
        scores, ids = self.index.search(query, config.TOP_K)

        return [
            {**self.chunks[i], "score": float(score)}
            for score, i in zip(scores[0], ids[0])
            if i != -1 and score >= config.MIN_SCORE
        ]
