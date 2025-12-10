# from qdrant_client import QdrantClient
# from fastembed import TextEmbedding

# client = QdrantClient(":memory:")

# model = TextEmbedding()
# emb = model.embed(["hello world"])[0]

# print(len(emb))

# from fastembed import TextEmbedding

# model = TextEmbedding()
# emb = list(model.embed(["hello world"]))[0]

# print(len(emb))


# from fastembed import TextEmbedding

# model = TextEmbedding()
# emb = list(model.embed(["hello world"]))[0]

# print("Embedding dimension:", len(emb))
# print("First 5 values:", emb[:5])

from sentence_transformers import SentenceTransformer
m = SentenceTransformer("sentence-transformers/all-mpnet-base-v2")
print(m.encode(["hello world"]))
