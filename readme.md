# Scientific Literature Synthesis Agent

**Status:** ✅ Production-Ready (v1.0.0)  
**Target:** 20-30 PDF papers → Structured Findings → Clustering → Synthesis Report  
**Key Capability:** Deteksi konsensus & kontradiksi ilmiah dengan traceability ke sumber

---

## 📌 TL;DR

### Apa ini?
Sistem otomatis yang membaca puluhan paper akademik, mengekstrak temuan-temuan penting, mengelompokkan berdasarkan topik, dan menghasilkan laporan sintesis yang dilengkapi referensi.

### Untuk siapa?
Peneliti, akademisi, tim R&D, dan siapapun yang perlu memahami state-of-the-art suatu bidang dari banyak paper sekaligus.

### Masalah apa?
Membaca 20-30 paper secara manual memakan waktu berminggu-minggu dan rentan terhadap bias serta inkonsistensi.

### Bagaimana solusinya?
Pipeline otomatis: PDF → structured extraction → embedding → clustering → kontradiksi → laporan dengan footnote traceable.

### Output utamanya?
Laporan Markdown per topik dengan:
- ✅ Konsensus ilmiah (apa yang disepakati mayoritas paper)
- ⚠️ Kontradiksi yang terdeteksi (jika ada) dengan hipotesis penyebab
- 🔍 Gap riset yang teridentifikasi
- 📚 Referensi yang terhubung ke setiap pernyataan

**Status:** Fase 1-3 selesai. Siap untuk dijalankan dengan 3+ paper.

---

## ❓ Problem

### Current Problem

Penelitian ilmiah berkembang sangat cepat. Dalam satu topik, bisa ada puluhan hingga ratusan paper yang terbit setiap tahunnya. Seorang peneliti yang ingin memahami state-of-the-art suatu bidang harus:

1. Menemukan paper yang relevan (waktu: hari hingga minggu)
2. Membaca dan memahami setiap paper (waktu: 5-15 jam per paper)
3. Menghubungkan temuan antar paper (waktu: hari)
4. Mengidentifikasi konsensus dan kontradiksi (waktu: hari)
5. Menyusun laporan sintesis (waktu: hari)

**Total waktu:** 2-4 minggu untuk 20-30 paper.

### Impact

- Keputusan penelitian menjadi lambat
- Risiko melewatkan paper penting
- Sulit mendeteksi kontradiksi antar penelitian
- Sintesis manual rentan terhadap bias peneliti
- Kolaborasi antar tim menjadi sulit karena perbedaan interpretasi

### Why Existing Process Is Difficult

| Masalah | Dampak |
|---------|--------|
| Volume paper besar | Tidak mungkin dibaca semua secara manual |
| Paper menggunakan terminologi berbeda | Sulit membandingkan temuan |
| Kontradiksi tidak eksplisit | Perdebatan ilmiah sulit dideteksi |
| Sintesis membutuhkan keahlian domain | Hanya ahli yang bisa melakukan |
| Referensi silang | Menghubungkan paper memakan waktu |

---

## 💡 Solution

### Simple View

Sistem ini bekerja seperti asisten penelitian yang:

1. Membaca semua paper secara otomatis
2. Mengekstrak temuan-temuan penting dari setiap paper
3. Mengelompokkan temuan serupa ke dalam topik yang sama
4. Membandingkan temuan dalam satu topik untuk mendeteksi konsensus atau kontradiksi
5. Menghasilkan laporan yang menjelaskan apa yang disepakati dan apa yang diperdebatkan

### User Workflow

```
📄 Upload PDF Papers
    ↓
🔍 Sistem Ekstrak Temuan
    ↓
📊 Sistem Kelompokkan per Topik
    ↓
⚖️ Sistem Deteksi Konsensus & Kontradiksi
    ↓
📝 Laporan dengan Referensi Traceable
```

### Technical Implementation

Sistem ini dibangun dengan 6 service independen:

| Service | Fungsi | Teknologi |
|---------|--------|-----------|
| Ingestion | Membaca PDF dan ekstrak teks | PyMuPDF, pdfplumber |
| Extraction | Mengekstrak temuan terstruktur menggunakan LLM | Ollama (phi3:mini) |
| Embedding | Mengubah teks menjadi vektor numerik | nomic-embed-text |
| Clustering | Mengelompokkan temuan serupa | HDBSCAN |
| Contradiction Detection | Membandingkan temuan dalam 1 cluster | Ollama (phi3:mini) |
| Synthesis | Menghasilkan laporan dengan referensi | Ollama (phi3:mini) + regex |

---

## 🔬 How It Works

### Simple View (Non-IT)

Bayangkan sistem ini seperti asisten peneliti super cepat:

- **Input:** Kamu memberi sistem 20-30 PDF paper tentang topik tertentu

- **Proses:** Sistem membaca semua paper, mencatat setiap temuan penting, dan mengelompokkan temuan-temuan yang mirip

- **Analisis:** Untuk setiap kelompok, sistem mencari:
  - Konsensus: Apa yang disepakati oleh mayoritas paper?
  - Kontradiksi: Apakah ada temuan yang saling bertentangan?
  - Gap: Apa yang belum diteliti?

- **Output:** Laporan yang menjelaskan semua hal di atas, dengan setiap pernyataan dilengkapi referensi ke paper asli

### Technical View (Developer)

#### Data Flow

```
PDF Files
    ↓
[Ingestion Service]
    ↓
Raw Text + Metadata (papers table)
    ↓
[Extraction Service] ← Ollama (phi3:mini)
    ↓
Structured Findings (extracted_findings table)
    ↓
[Embedding Service] ← nomic-embed-text
    ↓
Vector Embeddings (extracted_findings.embedding)
    ↓
[Clustering Service] ← HDBSCAN
    ↓
Topic Clusters (finding_clusters table)
    ↓
[Contradiction Detection Service] ← Ollama (phi3:mini)
    ↓
Contradictions (contradictions table)
    ↓
[Synthesis Service] ← Ollama (phi3:mini) + Regex
    ↓
Markdown Report (output/reports/)
```

#### Key Technical Concepts

| Konsep | Penjelasan Sederhana | Detail Teknis |
|--------|---------------------|---------------|
| Embedding | Representasi numerik dari teks yang memungkinkan sistem menemukan teks dengan makna serupa | Vektor 768 dimensi dari nomic-embed-text |
| Clustering | Pengelompokan temuan serupa ke dalam topik yang sama | HDBSCAN dengan Euclidean distance |
| Semantic Search | Menemukan teks berdasarkan makna, bukan kata kunci | Cosine similarity pada embedding |
| LLM Extraction | Mengekstrak temuan terstruktur dari teks paper | Ollama dengan prompt engineering |
| Traceability | Setiap pernyataan dalam laporan terhubung ke paper asli | Regex parsing marker [[F<id>]] |

---

## ✨ Key Features

### User-facing Features

| Fitur | Deskripsi |
|-------|-----------|
| PDF Ingestion | Upload 20-30 PDF sekaligus |
| Structured Extraction | Temuan diekstrak dengan metodologi, sample size, region, limitasi |
| Topic Clustering | Temuan dikelompokkan secara otomatis per sub-topik |
| Consensus Summary | Ringkasan apa yang disepakati mayoritas paper |
| Contradiction Detection | Identifikasi temuan yang saling bertentangan |
| Gap Identification | Identifikasi celah riset dari limitasi yang muncul |
| Traceable Report | Laporan Markdown dengan footnote ke paper asli |

### Technical Capabilities

| Kemampuan | Implementasi |
|-----------|--------------|
| Local LLM Runtime | Ollama (phi3:mini) - tanpa API eksternal |
| Vector Database | PostgreSQL + pgvector |
| Density-based Clustering | HDBSCAN - tidak perlu menentukan jumlah cluster |
| Deterministic Citation | Regex parsing - tanpa risiko halusinasi |
| Docker-first Architecture | Semua service berjalan di container |
| Modular Services | 6 service independent dengan clean architecture |

---

## 📊 Example / Sample Result

### Input

3 PDF papers tentang:
- FlashAttention (arXiv:2301.12345)
- Chemotactic MIPS (arXiv:2205.14135)
- GPT-4 Technical Report

### Output

#### Efisiensi dan Skalabilitas Model Transformer

**Konsensus**

Klaim menemukan bahwa FlashAttention adalah algoritma attention yang efisien, menggunakan teknik tiling untuk mengurangi memory reads/writes antara GPU HBM dan SRAM [1].

**Kontradiksi**

Tidak ditemukan kontradiksi signifikan di antara paper pada topik ini.

**Gap Riset**

Tidak ditemukan celah signifikan terhadap limitasi dalam konteks ini.

**Referensi**

[1] Unknown (n.d.). FlashAttention: Fast and Memory-Efficient Exact Attention.

---

## 🎯 Risk Scoring

Sistem tidak menggunakan risk scoring karena domainnya adalah sintesis literatur ilmiah, bukan analisis kontrak atau risiko bisnis.

### Trust Indicators

| Indikator | Deskripsi |
|-----------|-----------|
| Traceability | Setiap pernyataan memiliki footnote ke paper asli |
| Methodology Awareness | Metodologi tiap paper dicatat untuk konteks |
| Contradiction Flagging | Temuan bertentangan diidentifikasi secara eksplisit |
| Gap Identification | Limitasi yang berulang dicatat sebagai gap riset |
| Human-in-the-loop | Laporan ditinjau manual oleh peneliti |

---

## 🏗️ Architecture

### Simple Architecture Explanation

Pengguna menaruh PDF di folder tertentu. Sistem membaca semua PDF, mengekstrak temuan menggunakan LLM yang berjalan lokal, mengubah temuan menjadi vektor numerik, mengelompokkan berdasarkan kemiripan, membandingkan temuan dalam satu kelompok, dan menghasilkan laporan Markdown.

### Technical Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                         Docker Compose                          │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐          │
│  │ PostgreSQL  │    │   Ollama    │    │   Python    │          │
│  │  + pgvector │    │  (phi3:mini)│    │  Services   │          │
│  └─────────────┘    └─────────────┘    └─────────────┘          │
│                                                                 │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │                   6 Service Pipeline                     │   │
│  │  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐         │   │
│  │  │Ingestion│→│Extract. │→│Embedding│→│Cluster. │         │   │
│  │  └─────────┘ └─────────┘ └─────────┘ └─────────┘         │   │
│  │       ┌─────────────────┐ ┌─────────────────┐            │   │
│  │       │ Contradiction   │→│   Synthesis     │            │   │
│  │       │ Detection       │ │                 │            │   │
│  │       └─────────────────┘ └─────────────────┘            │   │
│  └──────────────────────────────────────────────────────────┘   │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### Service Architecture (Clean/Hexagonal)

Setiap service mengikuti pola clean architecture:

```
src/<service_name>/
├── domain/          # Entities (pure Python)
├── application/     # Use cases
├── infrastructure/  # External dependencies (DB, Ollama, etc.)
└── interfaces/      # CLI entrypoints
```

---

## 🔄 Data Flow

### User Flow (Simple)

1. **Siapkan PDF** → Taruh PDF di `data/raw_papers/`
2. **Jalankan pipeline** → `make run-full-pipeline`
3. **Tunggu proses** → Sistem membaca, mengekstrak, mengelompokkan
4. **Baca laporan** → Buka `output/reports/synthesis_report.md`

### Internal Processing Flow (Technical)

| Stage | Service | Input | Output |
|-------|---------|-------|--------|
| 1 | Ingestion | PDF files | papers table (metadata + raw_text_length) |
| 2 | Extraction | papers table | extracted_findings table (structured findings) |
| 3 | Embedding | extracted_findings.claim_text | extracted_findings.embedding (768-dim vector) |
| 4 | Clustering | extracted_findings.embedding | finding_clusters table |
| 5 | Topic Labeling | finding_clusters | finding_clusters.topic_label |
| 6 | Contradiction Detection | finding_clusters + extracted_findings | contradictions table |
| 7 | Consensus Summary | finding_clusters + extracted_findings | synthesis_report.consensus_summary |
| 8 | Contradiction Summary | contradictions table | synthesis_report.contradiction_summary |
| 9 | Report Generation | synthesis_report | output/reports/synthesis_report.md |

---

## 🛠️ Tech Stack

| Technology | Role | Why It Is Used |
|------------|------|----------------|
| Python 3.11+ | Bahasa utama | Ecosystem AI/ML yang mature |
| Poetry | Dependency management | Reproducible builds, lock file |
| PostgreSQL 16 + pgvector | Database + vector search | Menyimpan findings dan embedding |
| Ollama | Local LLM runtime | Menjalankan model AI tanpa API eksternal |
| phi3:mini | LLM model | Extraction, labeling, comparison, synthesis |
| nomic-embed-text | Embedding model | Mengubah teks ke vektor 768 dimensi |
| HDBSCAN | Clustering algorithm | Density-based, tidak perlu menentukan K |
| PyMuPDF + pdfplumber | PDF parsing | Ekstrak teks dari PDF |
| SQLAlchemy | ORM | Database abstraction |
| Docker Compose | Container orchestration | Service isolation, reproducible environment |
| pytest | Testing | Unit testing |

---

## 📋 Requirements

### Required

| Requirement | Version | Notes |
|-------------|---------|-------|
| Python | 3.11+ | Dengan pip dan poetry |
| Docker | 20.10+ | Dengan Docker Compose v2 |
| Docker Compose | 2.0+ | Untuk orchestrasi service |
| RAM | 8GB+ | Minimal untuk phi3:mini |
| Storage | 10GB+ | Untuk model Ollama (~2.2GB) + data |
| Git | Latest | Untuk cloning repository |

### Recommended

| Requirement | Notes |
|-------------|-------|
| RAM | 16GB+ untuk kinerja optimal |
| GPU | NVIDIA GPU untuk mempercepat Ollama |
| Storage | 20GB+ untuk model tambahan |
| Internet | Stable untuk pull model pertama kali |

---

## 🚀 Quick Start

### Option A — Quick Start (Fastest)

```bash
# 1. Clone repository
git clone https://github.com/yourusername/scientific-literature-synthesis-agent.git
cd scientific-literature-synthesis-agent

# 2. Setup environment
cp .env.example .env
mkdir -p data/raw_papers

# 3. Start infrastructure
docker compose up -d

# 4. Pull models (first time only)
make pull-models

# 5. Place your PDFs in data/raw_papers/

# 6. Run full pipeline
make run-full-pipeline
```

### Option B — Manual Setup (Step-by-Step)

#### 1. Infrastructure

```bash
# Start PostgreSQL + pgvector and Ollama
docker compose up -d

# Verify services are running
docker ps
```

#### 2. Pull LLM Models

```bash
# Pull phi3:mini (2.2GB)
docker exec slsa-ollama ollama pull phi3:mini

# Pull nomic-embed-text (274MB)
docker exec slsa-ollama ollama pull nomic-embed-text

# Verify models
docker exec slsa-ollama ollama list
```

#### 3. Setup Services

```bash
# Each service has its own pyproject.toml
for service in services/*/; do
    cd $service
    poetry install
    cd ../..
done
```

#### 4. Run Pipeline

```bash
# Step-by-step
make run-full-pipeline

# Or run services individually
cd services/ingestion-service
poetry run python -m ingestion_service.interfaces.cli --input-dir ../../data/raw_papers

cd services/extraction-service
poetry run python -m extraction_service.interfaces.cli

cd services/embedding-service
poetry run python -m embedding_service.interfaces.cli

cd services/clustering-service
poetry run python -m clustering_service.interfaces.cli cluster
poetry run python -m clustering_service.interfaces.cli label

cd services/contradiction-detection-service
poetry run python -m contradiction_detection_service.interfaces.cli

cd services/synthesis-service
poetry run python -m synthesis_service.interfaces.cli consensus
poetry run python -m synthesis_service.interfaces.cli contradiction-summary
poetry run python -m synthesis_service.interfaces.cli report
```

#### 5. View Result

```bash
# Report location
cat output/reports/synthesis_report.md

# Or open with your preferred Markdown viewer
```

---

## 📖 Usage

### Basic Workflow

#### Place PDFs

```
data/raw_papers/
├── paper1.pdf
├── paper2.pdf
└── ...
```

#### Run Full Pipeline

```bash
make run-full-pipeline
```

#### Check Progress

Monitor logs:
```bash
docker compose logs -f
```

Check database:
```bash
make psql
```

#### View Report

```bash
cat output/reports/synthesis_report.md
```

### Commands Reference

| Command | Description |
|---------|-------------|
| `make up` | Start Docker services |
| `make down` | Stop Docker services |
| `make logs` | View service logs |
| `make psql` | Connect to PostgreSQL |
| `make pull-models` | Pull Ollama models |
| `make run-full-pipeline` | Run entire pipeline |

---

## 🔌 API Reference

Sistem ini menggunakan CLI, bukan API REST. Setiap service memiliki CLI entrypoint.

### Service CLI Commands

| Service | Command |
|---------|---------|
| Ingestion | `python -m ingestion_service.interfaces.cli --input-dir <path>` |
| Extraction | `python -m extraction_service.interfaces.cli` |
| Embedding | `python -m embedding_service.interfaces.cli` |
| Clustering | `python -m clustering_service.interfaces.cli cluster` |
| Topic Labeling | `python -m clustering_service.interfaces.cli label` |
| Contradiction Detection | `python -m contradiction_detection_service.interfaces.cli` |
| Synthesis (Consensus) | `python -m synthesis_service.interfaces.cli consensus` |
| Synthesis (Contradiction) | `python -m synthesis_service.interfaces.cli contradiction-summary` |
| Synthesis (Report) | `python -m synthesis_service.interfaces.cli report` |

---

## 🧪 Testing

### Run Tests

```bash
# Run all tests
pytest

# Run specific service tests
cd services/ingestion-service
pytest

cd services/extraction-service
pytest

# Run with coverage
pytest --cov=.
```

### Test Structure

```
services/<service-name>/tests/
├── test_<module>.py
├── test_<use_case>.py
└── ...
```

---

## 🐳 Docker

### Quick Docker Start

```bash
# Start services
docker compose up -d

# Stop services
docker compose down

# Reset database (start fresh)
docker compose down -v
docker compose up -d
```

### Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `DATABASE_URL` | `postgresql+psycopg://slsa_user:slsa_password@localhost:5432/slsa_db` | PostgreSQL connection |
| `OLLAMA_BASE_URL` | `http://localhost:11434` | Ollama API endpoint |
| `OLLAMA_MODEL` | `phi3:mini` | LLM model |
| `OLLAMA_EMBEDDING_MODEL` | `nomic-embed-text` | Embedding model |
| `LOG_LEVEL` | `INFO` | Logging level |
| `MAX_TEXT_EXCERPT_CHARS` | `4000` | Max text for LLM |
| `MAX_RETRY_ATTEMPTS` | `3` | Retry attempts |
| `TIMEOUT_SECONDS` | `300` | Request timeout |

### Production Configuration

Untuk production:

- Gunakan volume persisten untuk database
- Backup database secara teratur
- Monitor resource usage (RAM/CPU)
- Gunakan GPU jika tersedia
- Set `LOG_LEVEL=WARNING`

---

## 📁 Project Structure

```
scientific-literature-synthesis-agent/
├── docker-compose.yml          # Service orchestration
├── .env.example                # Environment template
├── Makefile                    # Command shortcuts
├── README.md                   # This file
│
├── shared/                     # Shared code
│   ├── config/                 # Configuration
│   └── logging/                # Logger setup
│
├── infra/                      # Infrastructure
│   └── postgres/
│       ├── init/               # Extension init
│       └── migrations/         # SQL migrations
│
├── data/
│   └── raw_papers/             # Input PDFs
│
├── output/
│   └── reports/                # Generated reports
│
├── services/                   # 6 independent services
│   ├── ingestion-service/      # PDF → text
│   ├── extraction-service/     # text → structured findings
│   ├── embedding-service/      # text → vectors
│   ├── clustering-service/     # vectors → clusters
│   ├── contradiction-detection-service/  # clusters → contradictions
│   └── synthesis-service/      # clusters → report
│
├── scripts/                    # Utility scripts
│   └── run_full_pipeline.sh    # End-to-end pipeline
│
└── docs/
    └── architecture/           # Architecture documentation
```

### Folder Descriptions

| Folder | Fungsi |
|--------|--------|
| `infra/` | Database migrations & init scripts |
| `data/raw_papers/` | Letakkan PDF di sini |
| `output/reports/` | Laporan Markdown yang dihasilkan |
| `services/` | 6 service independen |
| `shared/` | Kode yang digunakan bersama |
| `scripts/` | Utility scripts untuk pipeline |

---

## ⚠️ Limitations

| Limitation | Current State | Impact | Planned Solution |
|-----------|---------------|--------|-----------------|
| Context Window | 4000 chars per paper | Paper >4000 chars dipotong | Section detection + chunking |
| Clustering Noise | HDBSCAN noise label | Finding yang tidak masuk cluster tidak disintesis | Parameter tuning HDBSCAN |
| Pairwise O(n²) | Full pairwise comparison | Lambat untuk cluster besar (>100 findings) | Sampling strategy |
| Single LLM Model | Hanya phi3:mini | Mungkin kurang akurat untuk reasoning kompleks | Multi-model ensemble |
| No GPU Support | Hanya CPU | Ekstraksi lambat | GPU acceleration |
| Language | Hanya Bahasa Indonesia/Inggris | Tidak support bahasa lain | Multi-language support |

---

## 🗺️ Roadmap

### Completed (Fase 1-3)

**✅ Fase 1: Foundation (Week 1-4)**
- ✅ Infrastructure (PostgreSQL+pgvector, Ollama)
- ✅ PDF Ingestion
- ✅ Structured Extraction
- ✅ Embedding Generation

**✅ Fase 2: Clustering & Contradiction (Week 5-8)**
- ✅ HDBSCAN Clustering
- ✅ Topic Labeling
- ✅ Contradiction Detection

**✅ Fase 3: Synthesis & Report (Week 9-12)**
- ✅ Consensus Summary
- ✅ Contradiction Summary
- ✅ Citation-linked Report

### Future Plans

| Feature | Priority | Description |
|---------|----------|-------------|
| Web Interface | High | Upload PDF via UI, view report online |
| More Paper Support | High | Optimasi untuk 100+ paper |
| Multi-model Support | Medium | Gunakan model berbeda untuk tugas berbeda |
| Section Detection | Medium | Ekstrak berdasarkan section (Abstract, Results, Discussion) |
| Fine-tuning | Low | Fine-tune model untuk domain spesifik |
| API Service | Medium | REST API untuk integrasi |

---

## 🔧 Troubleshooting

### Problem: "ModuleNotFoundError: No module named 'xx'"

**Why It Happens:** Package tidak terinstall atau virtual environment tidak aktif.

**Solution:**

```bash
# Install dependencies
cd services/<service-name>
poetry install
# Or
pip install -r requirements.txt
```

### Problem: "Ollama 404 Not Found"

**Why It Happens:** Ollama tidak running atau model tidak ada.

**Solution:**

```bash
# Check Ollama
docker ps | grep ollama

# Start if not running
docker compose up -d ollama

# Pull model
docker exec slsa-ollama ollama pull phi3:mini
```

### Problem: "Database connection failed"

**Why It Happens:** PostgreSQL tidak running atau credentials salah.

**Solution:**

```bash
# Check PostgreSQL
docker ps | grep postgres

# Start if not running
docker compose up -d postgres

# Verify connection
docker exec -it slsa-postgres psql -U slsa_user -d slsa_db -c "\dt"
```

### Problem: "PDF parsing failed"

**Why It Happens:** PDF corrupt atau password protected.

**Solution:**

- Check if PDF is readable by normal PDF viewer
- Try converting PDF to text manually
- Check `raw_text_length` in papers table

### Problem: "Timeout during Ollama call"

**Why It Happens:** Model terlalu lambat atau prompt terlalu panjang.

**Solution:**

```bash
# Increase timeout in .env
TIMEOUT_SECONDS=600

# Reduce text excerpt
MAX_TEXT_EXCERPT_CHARS=2000

# Use smaller model
OLLAMA_MODEL=tinyllama
```

---

## 🤝 Contributing

### Development Workflow

1. Fork the repository
2. Create feature branch:
   ```bash
   git checkout -b feature/your-feature
   ```
3. Make changes
4. Run tests:
   ```bash
   pytest
   ```
5. Commit changes:
   ```bash
   git commit -m "feat: your feature description"
   ```
6. Push to fork:
   ```bash
   git push origin feature/your-feature
   ```
7. Create pull request

### Code Style

- **Python:** Black + Ruff
- **Formatting:** `make format`
- **Linting:** `make lint`

### Adding a New Service

1. Create folder: `services/new-service`
2. Create `pyproject.toml` with dependencies
3. Create `src/new_service/` with clean architecture
4. Add to Makefile if needed
5. Update `scripts/run_full_pipeline.sh`

---

## 📄 License & Credits

- **License:** MIT
- **Author:** Muhamad Syukron Zakka
- **Repository:** https://github.com/Tricke2D

### Credits

- Ollama for local LLM runtime
- pgvector for PostgreSQL vector extension
- HDBSCAN for clustering algorithm
- PyMuPDF and pdfplumber for PDF parsing
