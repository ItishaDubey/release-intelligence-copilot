from typing import List
from pydantic import BaseModel

class SourceChunk(BaseModel):
    content: str
    source: str
    doc_type: str

class RAGResponse(BaseModel):
    answer: str
    risks: List[str] = []
    blockers: List[str] = []
    assumptions: List[str] = []
    sources: List[SourceChunk]
