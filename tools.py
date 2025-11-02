from langchain_core.tools import StructuredTool
from pathlib import Path

BASE_WORK_DIR = Path('workplace').resolve()

BASE_WORK_DIR.mkdir(exist_ok=True)

def write_file(path: str, content: str) -> str :
    """Write a file under workspace/ given path and the full file contents."""
    target = (BASE_WORK_DIR / Path(path)).resolve()

    if not str(target).startswith(str(BASE_WORK_DIR)):
        return "ERROR: path outside allowed workspace"
    target.parent.mkdir(parents=True, exist_ok=True)
    with open(target, "w", encoding="utf-8") as f :
        f.write(content)
    return f"WROTE {target}"

file_write_tool = StructuredTool.from_function(
    write_file,
    name="write_files",
    description="Write a file under workspace/ given path and the full file contents. Input should be JSON: {'path': 'file.py', 'content': '...'}"
)

# RAG search function will be added here later
def search_docs(query: str) -> str:
    """Search the documentation and return relevant information."""
    from vectorstore import retriever
    docs = retriever.invoke(query)
    if not docs:
        return "No relevant information found in the documentation."

    result = "Found the following relevant information:\n\n"
    for i, doc in enumerate(docs, 1):
        result += f"[Source {i}]:\n{doc.page_content}\n\n"
    return result

rag_search_tool = StructuredTool.from_function(
    search_docs,
    name="search_documentation",
    description="Search the loaded documentation for relevant information. Use this tool when you need to find specific information from the docs folder. Input should be a search query string."
)

