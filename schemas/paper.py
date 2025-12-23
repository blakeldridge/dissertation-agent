from pydantic import BaseModel
from typing import List, Optional

class PaperMetadata(BaseModel):
    id: str
    title: str
    abstract: str
    pdf_url: str
    year: int
    source: str
    authors: List[str]
    citation_count: Optional[int] = None
    keywords: List[str] = []

class PaperContent(BaseModel):
    paper_id: str
    title: str
    authors: List[str]

    problem_statement: str
    methodology: str
    model_architecture: str
    inputs: str
    outputs: str

    datasets: str
    training_setup: str
    metrics: str
    results: str

    baselines: str
    limitations: str
    failure_cases: str
    assumptions: str

    code_available: Optional[bool] = None
    notes: Optional[str] = None
