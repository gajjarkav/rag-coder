import chromadb
from langchain_community.vectorstores import Chroma
from agent import *

from agent import documents

# Use new ChromaDB client initialization (non-deprecated)
client = chromadb.PersistentClient(path=".chromadb")

vectorstore = Chroma.from_documents(
    documents=documents,
    embedding=huggingface_embeddings,
    collection_name="project_docs",
    client=client
)


retriever = vectorstore.as_retriever(search_type="similarity", search_kwargs={'k': 4})

