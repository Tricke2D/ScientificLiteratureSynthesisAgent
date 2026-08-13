from extraction_service.infrastructure.extraction_prompt_builder import (
    EXTRACTION_SYSTEM_PROMPT, build_extraction_prompt
)
from extraction_service.infrastructure.ollama_llm_client import call_ollama_generate
from extraction_service.infrastructure.extraction_response_parser import (
    parse_extraction_response, ExtractionParseError
)
from extraction_service.infrastructure.finding_repository import FindingRepository

MAX_RETRY_ATTEMPTS = 2
MAX_TEXT_EXCERPT_CHARS = 2000

class ExtractFindingsUseCase:
    def __init__(self, repository: FindingRepository):
        self._repository = repository

    def execute(self, paper_id: int, paper_title: str, raw_text: str) -> int:
        text_excerpt = raw_text[:MAX_TEXT_EXCERPT_CHARS]
        prompt = build_extraction_prompt(paper_title, text_excerpt)

        last_error = None
        for attempt in range(1, MAX_RETRY_ATTEMPTS + 1):
            try:
                raw_response = call_ollama_generate(EXTRACTION_SYSTEM_PROMPT, prompt)
                print(f"[DEBUG] Raw response for paper {paper_id} (attempt {attempt}):")
                print(raw_response[:500])  # Print 500 karakter pertama
                print("...")
                
                findings = parse_extraction_response(raw_response, paper_id)
                self._repository.save_many(findings)
                print(f"[OK] paper_id={paper_id}: {len(findings)} finding tersimpan (percobaan {attempt})")
                return len(findings)
            except ExtractionParseError as error:
                last_error = error
                print(f"[RETRY {attempt}/{MAX_RETRY_ATTEMPTS}] paper_id={paper_id}: {error}")

        print(f"[FAILED] paper_id={paper_id} gagal setelah {MAX_RETRY_ATTEMPTS} percobaan: {last_error}")
        return 0