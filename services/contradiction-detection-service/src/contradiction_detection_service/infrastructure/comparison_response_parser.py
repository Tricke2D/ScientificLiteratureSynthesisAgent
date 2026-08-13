import json
from contradiction_detection_service.domain.comparison_result import ComparisonResult

VALID_STATUSES = {"consistent", "partial_agreement", "contradiction"}

class ComparisonParseError(Exception):
    pass

def parse_comparison_response(raw_response: str, finding_a_id: int, finding_b_id: int) -> ComparisonResult:
    try:
        parsed = json.loads(raw_response)
    except json.JSONDecodeError as error:
        raise ComparisonParseError(f"JSON tidak valid: {error}")

    status = parsed.get("agreement_status")
    if status not in VALID_STATUSES:
        raise ComparisonParseError(f"agreement_status tidak valid: {status}")

    return ComparisonResult(
        finding_a_id=finding_a_id,
        finding_b_id=finding_b_id,
        agreement_status=status,
        contradiction_type=parsed.get("contradiction_type"),
        possible_explanation=parsed.get("possible_explanation"),
    )