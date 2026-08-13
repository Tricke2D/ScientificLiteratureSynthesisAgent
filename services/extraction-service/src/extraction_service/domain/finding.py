from dataclasses import dataclass
from typing import Optional

@dataclass
class Finding:
    paper_id: int
    claim_text: str
    methodology_summary: Optional[str] = None
    sample_size: Optional[int] = None
    region: Optional[str] = None
    limitation_text: Optional[str] = None
