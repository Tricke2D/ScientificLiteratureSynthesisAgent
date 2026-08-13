from dataclasses import dataclass
from typing import Optional

@dataclass
class ComparisonResult:
    finding_a_id: int
    finding_b_id: int
    agreement_status: str  # "consistent" | "partial_agreement" | "contradiction"
    contradiction_type: Optional[str] = None
    possible_explanation: Optional[str] = None

    @property
    def is_genuine_contradiction(self) -> bool:
        return self.agreement_status == "contradiction"
