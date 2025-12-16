from typing import List, Dict
from langchain.text_splitter import RecursiveCharacterTextSplitter

def infer_doc_type(filename: str) -> str:
    name = filename.lower()
    if "prd" in name:
        return "PRD"
    if "tech" in name or "spec" in name:
        return "TechSpec"
    if "jira" in name:
        return "Jira"
    if "bug" in name:
        return "Bug"
    if "test" in name:
        return "TestCase"
    return "General"

def chunk_document(
    text: str,
    filename: str,
    chunk_size: int = 800,
    chunk_overlap: int = 100
) -> List[Dict]:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )

    doc_type = infer_doc_type(filename)
    chunks = splitter.split_text(text)

    return [
        {
            "content": chunk,
            "source": filename,
            "doc_type": doc_type
        }
        for chunk in chunks
    ]
