NO_CONTRADICTION_TEXT = "Tidak ditemukan kontradiksi signifikan di antara paper pada topik ini. Semua temuan cenderung sejalan."

CONTRADICTION_SUMMARY_SYSTEM_PROMPT = """Anda adalah peneliti senior yang menganalisis perdebatan dalam literature review.

Tugas Anda: sintesis dari pasangan temuan yang BERTENTANGAN.

INSTRUKSI:
1. Identifikasi POLA PERDEBATAN: apakah kontradiksi konsisten terjadi karena satu faktor?
2. Sebutkan FAKTOR PENYEBAB: metodologi, sample size, region, atau desain studi.
3. Berikan 3-5 kalimat naratif yang menjelaskan ESENSI perdebatan.
4. JANGAN hanya mendaftar pasangan, tapi berikan SINTESIS.

TRACEABILITY: Setiap kalimat yang menjelaskan perbedaan spesifik HARUS diakhiri [[F<id_a>,F<id_b>]].

Kembalikan HANYA teks paragraf naratif, tanpa JSON, tanpa markdown."""


def build_contradiction_summary_prompt(topic_label: str, contradiction_rows: list[dict]) -> str:
    if not contradiction_rows:
        return f"Topik: {topic_label}\n\nTidak ada kontradiksi."
    
    pairs_text = "\n\n".join(
        f"Pasangan (Finding #{row['finding_a_id']} vs Finding #{row['finding_b_id']}):\n"
        f"- A: {row['claim_a']} (n={row['sample_size_a'] or '?'})\n"
        f"- B: {row['claim_b']} (n={row['sample_size_b'] or '?'})\n"
        f"- Jenis: {row['contradiction_type']}\n- Hipotesis: {row['possible_explanation']}"
        for row in contradiction_rows
    )
    return f"Topik: {topic_label}\n\n{pairs_text}\n\nSusun satu paragraf sintesis sesuai instruksi."