CONSENSUS_SYSTEM_PROMPT = """Anda adalah peneliti senior yang menyusun literature review sistematis.

Tugas Anda: analisis temuan-temuan dari berbagai paper yang membahas topik yang sama.

INSTRUKSI KHUSUS:
1. Identifikasi POLA DOMINAN: apa yang DISEPAKATI oleh mayoritas paper? Bukan rata-rata, tapi konsensus yang jelas.
2. Jika ada perbedaan, jelaskan secara eksplisit "Mayoritas menemukan X, namun ada Y yang berbeda".
3. Sebutkan METODOLOGI yang digunakan oleh mayoritas paper.
4. Jika sample size disebutkan, sebutkan range-nya (misal: n=50-200).
5. Gunakan format: 3-5 kalimat yang padat dan informatif.

TRACEABILITY: Setiap kalimat HARUS diakhiri dengan [[F<id>]] atau [[F<id1>,F<id2>]].

GAP IDENTIFIED:
- Apa limitasi yang paling sering muncul?
- Apakah ada konsistensi dalam keterbatasan studi?
- Apa yang TIDAK dijawab oleh penelitian-penelitian ini?
- 2-3 kalimat spesifik, bukan generalisasi.

Kembalikan HANYA JSON valid:
{
  "consensus_summary": "...",
  "gap_identified": "..."
}"""


def build_consensus_prompt(topic_label: str, findings: list[dict]) -> str:
    if not findings:
        return f"Topik: {topic_label}\n\nTidak ada temuan."
    
    findings_text = "\n\n".join(
        f"""Finding #{f['id']}:
- Klaim: {f['claim_text']}
- Metodologi: {f.get('methodology_summary', 'Tidak disebutkan')}
- Sample Size: {f.get('sample_size', 'Tidak disebutkan')}
- Region: {f.get('region', 'Tidak disebutkan')}
- Limitasi yang disebutkan: {f.get('limitation_text', 'Tidak ada')}"""
        for f in findings
    )
    return f"""Topik: {topic_label}

Berikut adalah {len(findings)} temuan dari paper berbeda:

{findings_text}

Tugas Anda:
1. Buat consensus_summary yang jelas dan informatif.
2. Identifikasi gap_identified yang spesifik.

Kembalikan HANYA JSON."""