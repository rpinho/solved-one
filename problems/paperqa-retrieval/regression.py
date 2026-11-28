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


def test_equal_size_stores_keep_their_own_search_results():
    async def check():
        doc = Doc(docname="doc", dockey="doc", citation="A reference")
        stores = []
        for vectors in ([[1, 0], [0, 1]], [[0, 1], [1, 0]]):
            texts = [Text(text=name, name=name, doc=doc, embedding=vector)
                     for name, vector in zip(("first", "second"), vectors)]
            store = NumpyVectorStore()
            await store.add_texts_and_embeddings(texts)
            stores.append(store)

        for index, expected in [(0, "first"), (1, "second"), (0, "first")]:
            texts, scores = await stores[index].similarity_search("query", 1, Embedding())
            assert [text.name for text in texts] == [expected]
            assert list(scores) == [1.0]

    asyncio.run(check())
