from dataclasses import dataclass
from typing import Optional

@dataclass
class Paper:
    title: str
    filename: str
    raw_text: str
    authors: Optional[str] = None
    year: Optional[int] = None

    @property
    def raw_text_length(self) -> int:
        return len(self.raw_text)
