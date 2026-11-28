"""Repeat offline retrieval after the embedding index has warmed."""
import asyncio
import json

import numpy as np
from paperqa.llms import NumpyVectorStore
from paperqa.types import Doc, Text


class FixtureEmbedding:
    """Return precomputed query vectors through the embedding interface."""

    def __init__(self, queries):
        self.queries = queries

    def set_mode(self, mode):
        pass

    async def embed_documents(self, texts):
        return [self.queries[text] for text in texts]


def prepare(installed, work, seed):
    rng = np.random.default_rng(seed)
    vectors = rng.normal(size=(4500, 640))
    vectors[0] = 0
    vectors[1] = vectors[2]
    queries = {f"query-{i}": vector.tolist() for i, vector in enumerate(rng.normal(size=(7, 640)))}
    embedder = FixtureEmbedding(queries)
    docs = [Doc(docname=f"doc-{i}", citation=f"Reference {i}", dockey=f"doc-{i}") for i in range(17)]
    texts = [
        Text(text=f"synthetic passage {i}", name=f"passage-{i}", doc=docs[i % len(docs)],
             embedding=vector.tolist())
        for i, vector in enumerate(vectors)
    ]

    def sample():
        store = NumpyVectorStore()
        asyncio.run(store.add_texts_and_embeddings(texts))

        async def retrieve():
            output = {}
            for query in queries:
                # The already-indexed Docs path supplies no new texts.
                await store.add_texts_and_embeddings([])
                results, scores = await store.partitioned_similarity_search(
                    query, 19, embedder, lambda text: int(text.doc.dockey[4:]) % 5
                )
                output[query + "-names"] = json.dumps([part.name for part in results]).encode()
                output[query + "-scores"] = (np.asarray(scores, dtype="f8"),)
            return output

        def call():
            return asyncio.run(retrieve())

        return call

    return sample
