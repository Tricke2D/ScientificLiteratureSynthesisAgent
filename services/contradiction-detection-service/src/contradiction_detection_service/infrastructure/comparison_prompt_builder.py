COMPARISON_SYSTEM_PROMPT = """Kamu adalah asisten riset yang membandingkan dua temuan dari
paper akademik berbeda yang membahas sub-topik sama.

Tugasmu: tentukan apakah kedua temuan ini SEJALAN, SEBAGIAN SEJALAN, atau BERTENTANGAN.
- "consistent": kedua temuan mengarah ke kesimpulan yang sama
- "partial_agreement": arah kesimpulan sama, tapi kekuatan/effect size berbeda (BUKAN kontradiksi)
- "contradiction": arah kesimpulan benar-benar berlawanan

Kembalikan HANYA JSON dengan format:
{
  "agreement_status": "consistent" | "partial_agreement" | "contradiction",
  "contradiction_type": "opposite_direction" | "effect_size_mismatch" | null,
  "possible_explanation": "penjelasan singkat atau null"
}"""

def build_comparison_prompt(finding_a: dict, finding_b: dict) -> str:
    return f"""Temuan A:
- Klaim: {finding_a['claim_text']}
- Metodologi: {finding_a.get('methodology_summary', 'tidak disebutkan')}
- Sample size: {finding_a.get('sample_size', 'tidak disebutkan')}
- Region: {finding_a.get('region', 'tidak disebutkan')}

Temuan B:
- Klaim: {finding_b['claim_text']}
- Metodologi: {finding_b.get('methodology_summary', 'tidak disebutkan')}
- Sample size: {finding_b.get('sample_size', 'tidak disebutkan')}
- Region: {finding_b.get('region', 'tidak disebutkan')}

Bandingkan kedua temuan di atas."""