"""Check distinct search outputs after adding texts or clearing the store."""
import asyncio

from paperqa.llms import NumpyVectorStore
from paperqa.types import Doc, Text


class Embedding:
    def set_mode(self, mode):
        pass

    async def embed_documents(self, texts):
        return [[1, 0] for _ in texts]


def test_add_clear_and_query():
    async def check():
        doc = Doc(docname="doc", dockey="doc", citation="A reference")
        off_axis = Text(text="off axis", name="off", doc=doc, embedding=[0, 1])
        on_axis = Text(text="on axis", name="on", doc=doc, embedding=[1, 0])
        store = NumpyVectorStore()
        await store.add_texts_and_embeddings([off_axis])
        await store.add_texts_and_embeddings([])
        assert await store.similarity_search("query", 2, Embedding()) == ([off_axis], [0])
        await store.add_texts_and_embeddings([on_axis])
        assert await store.similarity_search("query", 2, Embedding()) == ([on_axis, off_axis], [1, 0])
        store.clear()
        assert await store.similarity_search("query", 2, Embedding()) == ([], [])

    asyncio.run(check())


def test_partition_alternates_two_document_groups():
    async def check():
        doc = Doc(docname="doc", dockey="doc", citation="A reference")
        texts = [
            Text(text=f"text {i}", name=str(i), doc=doc, embedding=vector)
            for i, vector in enumerate(([1, 0], [-1, 0], [0, 1]))
        ]
        store = NumpyVectorStore()
        await store.add_texts_and_embeddings(texts)
        result, scores = await store.partitioned_similarity_search(
            "query", 3, Embedding(), lambda text: int(text.name) % 2,
        )
        assert [text.name for text in result] == ["0", "1", "2"]
        assert scores == [1, -1, 0]

    asyncio.run(check())
