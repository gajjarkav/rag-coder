from pathlib import Path
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import TextLoader
from langchain_huggingface import HuggingFaceEmbeddings
import chromadb


DOCS_DIR = Path('docs')
files = list(DOCS_DIR.glob('**/*.txt')) + list(DOCS_DIR.glob('**/*.md'))

splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100)

documents = []

huggingface_embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

for f in files :
    loader = TextLoader(str(f), encoding='utf-8')

    docs = loader.load()

    for doc in docs :
        docs_chunk = splitter.split_documents([doc])
        documents.extend(docs_chunk)

print(f"Loaded {len(documents)} documents.✅")

