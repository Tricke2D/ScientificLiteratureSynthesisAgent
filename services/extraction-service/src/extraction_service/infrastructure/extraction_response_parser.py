import json
import re
from typing import List, Optional
from extraction_service.domain.finding import Finding

class ExtractionParseError(Exception):
    pass

def clean_json_response(raw_response: str) -> str:
    """Bersihkan komentar // dan trailing commas dari JSON response"""
    # Hapus komentar // (sampai akhir baris)
    lines = raw_response.split('\n')
    cleaned_lines = []
    for line in lines:
        # Cari posisi // di luar string
        in_string = False
        escaped = False
        comment_pos = -1
        for i, char in enumerate(line):
            if escaped:
                escaped = False
                continue
            if char == '\\':
                escaped = True
                continue
            if char == '"' and not escaped:
                in_string = not in_string
                continue
            if char == '/' and i + 1 < len(line) and line[i+1] == '/' and not in_string:
                comment_pos = i
                break
        if comment_pos != -1:
            line = line[:comment_pos]
        cleaned_lines.append(line)
    
    cleaned = '\n'.join(cleaned_lines)
    
    # Hapus trailing commas di object/array
    cleaned = re.sub(r',\s*}', '}', cleaned)
    cleaned = re.sub(r',\s*]', ']', cleaned)
    
    return cleaned

def parse_extraction_response(raw_response: str, paper_id: int) -> List[Finding]:
    try:
        # Bersihkan response terlebih dahulu
        cleaned_response = clean_json_response(raw_response)
        
        # Coba parse JSON
        parsed_items = json.loads(cleaned_response)
    except json.JSONDecodeError as error:
        # Kalau masih error, coba ekstrak JSON array dari teks
        try:
            # Cari pola JSON array
            json_match = re.search(r'\[\s*\{.*\}\s*\]', raw_response, re.DOTALL)
            if json_match:
                cleaned_response = clean_json_response(json_match.group())
                parsed_items = json.loads(cleaned_response)
            else:
                raise ExtractionParseError(f"JSON tidak valid dari LLM: {error}")
        except Exception as e:
            raise ExtractionParseError(f"JSON tidak valid dari LLM: {error}")

    if not isinstance(parsed_items, list):
        raise ExtractionParseError("Response LLM bukan JSON array")

    findings = []
    for item in parsed_items:
        claim_text = item.get("claim_text")
        if not claim_text:
            continue

        findings.append(Finding(
            paper_id=paper_id,
            claim_text=claim_text,
            methodology_summary=item.get("methodology_summary"),
            sample_size=_safe_int(item.get("sample_size")),
            region=item.get("region"),
            limitation_text=item.get("limitation_text"),
        ))

    return findings

def _safe_int(value) -> Optional[int]:
    if value is None:
        return None
    if isinstance(value, int):
        return value
    try:
        digits = "".join(ch for ch in str(value) if ch.isdigit())
        return int(digits) if digits else None
    except ValueError:
        return None