import re
from typing import Optional

YEAR_PATTERN = re.compile(r"\b(19|20)\d{2}\b")

def guess_title(first_page_text: str) -> str:
    lines = [line.strip() for line in first_page_text.splitlines() if line.strip()]
    return lines[0] if lines else "Untitled Paper"

def guess_year(full_text: str) -> Optional[int]:
    match = YEAR_PATTERN.search(full_text[:2000])
    return int(match.group()) if match else None