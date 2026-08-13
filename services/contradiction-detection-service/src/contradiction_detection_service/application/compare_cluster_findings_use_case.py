from contradiction_detection_service.domain.comparison_result import ComparisonResult
from contradiction_detection_service.infrastructure.pair_generator import generate_pairs
from contradiction_detection_service.infrastructure.comparison_prompt_builder import (
    build_comparison_prompt, COMPARISON_SYSTEM_PROMPT
)
from contradiction_detection_service.infrastructure.ollama_comparison_client import call_ollama_comparison
from contradiction_detection_service.infrastructure.comparison_response_parser import (
    parse_comparison_response, ComparisonParseError
)

MAX_RETRY_ATTEMPTS = 2
MAX_PAIRS_TO_COMPARE = 3  # Batasi hanya 3 pasangan per cluster

class CompareClusterFindingsUseCase:
    def __init__(self, findings_lookup: dict[int, dict]):
        self._findings_lookup = findings_lookup

    def execute(self, finding_ids_in_cluster: list[int]) -> list[ComparisonResult]:
        all_pairs = generate_pairs(finding_ids_in_cluster)
        # Ambil hanya MAX_PAIRS_TO_COMPARE pasangan pertama
        pairs = all_pairs[:MAX_PAIRS_TO_COMPARE]
        print(f"  {len(all_pairs)} total pasangan, hanya {len(pairs)} yang akan dibandingkan (demo)")

        results = []
        for finding_a_id, finding_b_id in pairs:
            result = self._compare_pair(finding_a_id, finding_b_id)
            if result:
                results.append(result)
        return results

    def _compare_pair(self, finding_a_id: int, finding_b_id: int) -> ComparisonResult | None:
        finding_a = self._findings_lookup[finding_a_id]
        finding_b = self._findings_lookup[finding_b_id]
        prompt = build_comparison_prompt(finding_a, finding_b)

        for attempt in range(1, MAX_RETRY_ATTEMPTS + 1):
            try:
                raw_response = call_ollama_comparison(COMPARISON_SYSTEM_PROMPT, prompt)
                return parse_comparison_response(raw_response, finding_a_id, finding_b_id)
            except ComparisonParseError as error:
                print(f"  [RETRY {attempt}/{MAX_RETRY_ATTEMPTS}] pair ({finding_a_id},{finding_b_id}): {error}")

        print(f"  [FAILED] pair ({finding_a_id},{finding_b_id}) gagal setelah {MAX_RETRY_ATTEMPTS} percobaan")
        return None