from dataclasses import dataclass
from typing import List

@dataclass
class PaperSection:
    section_name: str
    content: str

@dataclass
class ResearchPaper:
    paper_id: str
    title: str
    sections: List[PaperSection]
