import json

class ConsensusParseError(Exception):
    pass

def parse_consensus_response(raw_response: str) -> dict:
    try:
        parsed = json.loads(raw_response)
    except json.JSONDecodeError as error:
        raise ConsensusParseError(f"JSON tidak valid: {error}")

    if "consensus_summary" not in parsed or "gap_identified" not in parsed:
        raise ConsensusParseError("Field consensus_summary/gap_identified tidak lengkap")

    return {
        "consensus_summary": parsed["consensus_summary"],
        "gap_identified": parsed["gap_identified"],
    }
