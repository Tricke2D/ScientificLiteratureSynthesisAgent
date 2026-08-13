import requests

OLLAMA_BASE_URL = "http://localhost:11434"
OLLAMA_MODEL = "phi3:mini"

LABELING_SYSTEM_PROMPT = """Kamu adalah asisten riset. Kamu akan diberikan beberapa klaim
dari paper akademik yang sudah dikelompokkan karena membahas sub-topik yang sama.
Buatlah SATU label topik singkat (maksimal 8 kata) dalam Bahasa Indonesia yang
merangkum kesamaan sub-topik dari klaim-klaim tersebut.

Kembalikan HANYA teks label, tanpa tanda kutip, tanpa penjelasan tambahan."""


def generate_topic_label(sample_claims: list[str]) -> str:
    claims_text = "\n".join(f"- {claim}" for claim in sample_claims)
    response = requests.post(
        f"{OLLAMA_BASE_URL}/api/generate",
        json={
            "model": OLLAMA_MODEL,
            "system": LABELING_SYSTEM_PROMPT,
            "prompt": f"Klaim-klaim:\n{claims_text}",
            "stream": False,
            "options": {"temperature": 0.2},
        },
        timeout=60,
    )
    response.raise_for_status()
    label = response.json()["response"].strip()
    return label or "Unlabeled Cluster"
