
# LabMate AI

LabMate AI merupakan aplikasi asisten laboratorium berbasis kecerdasan buatan yang menggabungkan Retrieval-Augmented Generation (RAG) dan Model Context Protocol (MCP) untuk membantu pengguna mendapatkan informasi mengenai prosedur laboratorium dan inventaris peralatan melalui antarmuka percakapan.

Proyek ini dikembangkan secara individu sebagai Capstone Project KSM AIoT UPN Veteran Jakarta 2026.

## Latar Belakang

Informasi mengenai prosedur penggunaan alat, tata tertib, peminjaman, dan ketersediaan peralatan laboratorium sering kali tersimpan dalam sumber yang berbeda. Kondisi tersebut dapat menyulitkan mahasiswa dalam memperoleh informasi yang dibutuhkan secara cepat.

LabMate AI dikembangkan untuk mengintegrasikan informasi dari dokumen dan database inventaris ke dalam satu antarmuka percakapan berbasis AI.

## Fitur Utama

- Menjawab pertanyaan berdasarkan dokumen menggunakan RAG.
- Pencarian informasi berdasarkan kemiripan makna menggunakan embedding.
- Pengecekan ketersediaan dan kondisi peralatan melalui MCP.
- Penggabungan informasi dari dokumen dan database.
- Menampilkan referensi sumber jawaban.
- Memahami konteks percakapan sebelumnya.
- Menampilkan aktivitas retrieval dan pemanggilan MCP tools.
- Mencatat aktivitas sistem melalui logging.
- Menangani pertanyaan dengan informasi yang tidak tersedia.
- Menolak pertanyaan di luar cakupan laboratorium.
- Antarmuka chatbot minimalis dengan tema gelap.

## Teknologi yang Digunakan

| Teknologi | Kegunaan |
|---|---|
| Python | Bahasa pemrograman utama |
| Streamlit | Antarmuka chatbot |
| Google Gemini API | Large Language Model |
| Sentence Transformers | Menghasilkan embedding teks |
| ChromaDB | Penyimpanan dan pencarian vektor |
| SQLite | Database inventaris laboratorium |
| MCP Python SDK | Komunikasi dan pemanggilan tools |
| HTML & CSS | Kustomisasi antarmuka |
| Git & GitHub | Pengelolaan versi proyek |

## Arsitektur Sistem

```mermaid
flowchart TD
    A[Pengguna] --> B[Streamlit Chat UI]
    B --> C[AI Orchestrator]
    C --> D[RAG Retriever]
    D <--> E[(ChromaDB)]
    D --> F[Gemini API]
    F <-->|Function Calling| G[MCP Client]
    G <--> H[MCP Server]
    H <--> I[(SQLite)]
    F --> J[Jawaban dan Referensi]
    J --> B
```

Sistem melakukan pencarian dokumen secara otomatis melalui RAG. Apabila pertanyaan membutuhkan informasi inventaris, Gemini akan memanggil MCP tools untuk mengambil data dari SQLite.

Hasil pencarian dokumen dan pemanggilan tools kemudian digunakan sebagai konteks untuk menghasilkan jawaban.

## Struktur Proyek

```text
labmate-ai/
├── .streamlit/
│   └── config.toml
├── app/
│   ├── __init__.py
│   ├── llm.py
│   ├── tools.py
│   ├── memory.py
│   ├── logger.py
│   └── activity.py
├── assets/
│   └── style.css
├── data/
│   └── documents/
├── database/
│   ├── __init__.py
│   ├── init_db.py
│   └── queries.py
├── mcp_server/
│   ├── __init__.py
│   ├── server.py
│   └── client.py
├── rag/
│   ├── __init__.py
│   ├── loader.py
│   ├── chunker.py
│   ├── embedder.py
│   ├── indexer.py
│   └── retriever.py
├── app.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Instalasi dan Cara Menjalankan

### 1. Clone Repository

```bash
git clone https://github.com/lejakjak/labmate.git
cd labmate
```

### 2. Membuat Virtual Environment

```bash
python -m venv .venv
```

Aktifkan virtual environment pada Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Instalasi Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Konfigurasi API Key

Buat file `.env` pada folder utama proyek, kemudian isi konfigurasi berikut:

```env
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-3.5-flash-lite
```

API Key dapat diperoleh melalui Google AI Studio:

https://aistudio.google.com/apikey

### 5. Inisialisasi Database

```bash
python -m database.init_db
```

### 6. Membuat Index Dokumen RAG

```bash
python -m rag.indexer
```

### 7. Menjalankan Aplikasi

```bash
python -m streamlit run app.py
```

Akses aplikasi melalui browser:

http://localhost:8501

## Sumber Pengetahuan RAG

LabMate AI menggunakan lima dokumen simulasi sebagai sumber pengetahuan:

| Dokumen | Isi |
|---|---|
| sop_arduino.txt | Prosedur penggunaan Arduino Uno |
| sop_esp32.txt | Prosedur penggunaan ESP32 |
| sop_multimeter.txt | Prosedur penggunaan multimeter |
| sop_peminjaman.txt | Prosedur peminjaman alat |
| tata_tertib.txt | Peraturan dan jam operasional laboratorium |

Model embedding yang digunakan adalah paraphrase-multilingual-MiniLM-L12-v2 dengan dimensi vektor 384.

## MCP Tools

LabMate AI menyediakan tiga MCP tools:

| Tool | Fungsi |
|---|---|
| check_equipment | Memeriksa informasi peralatan tertentu |
| show_all_equipment | Menampilkan seluruh inventaris |
| inventory_summary | Menampilkan ringkasan inventaris laboratorium |

Seluruh tools mengambil informasi dari database SQLite melalui MCP Server.

## Contoh Penggunaan

### Pertanyaan RAG

- Bagaimana prosedur penggunaan ESP32?
- Berapa lama maksimal peminjaman alat?
- Kapan laboratorium beroperasi?

### Pertanyaan MCP

- Berapa jumlah ESP32 yang tersedia?
- Di mana lokasi penyimpanan multimeter?
- Berapa total peralatan laboratorium?

### Pertanyaan Gabungan RAG dan MCP

- Apakah ESP32 tersedia dan bagaimana cara menggunakannya?

### Informasi Tidak Tersedia

- Berapa biaya peminjaman Arduino Uno?

Sistem diharapkan menyampaikan bahwa informasi tersebut tidak ditemukan tanpa mengarang jawaban.

### Pertanyaan di Luar Cakupan

- Siapa pemain sepak bola terbaik?

Sistem diharapkan menolak pertanyaan karena tidak berkaitan dengan informasi laboratorium.

## Keterbatasan Sistem

- Dokumen dan data inventaris yang digunakan merupakan data simulasi, bukan data resmi laboratorium UPN Veteran Jakarta.
- Aplikasi membutuhkan koneksi internet untuk mengakses Gemini API.
- Riwayat percakapan belum disimpan secara permanen.
- Kualitas jawaban bergantung pada relevansi dan kelengkapan sumber pengetahuan.
- Validasi setiap klaim dalam jawaban AI terhadap sumber belum dilakukan secara otomatis.

## Pengembang

Ajwa Zaky Mahyuda

GitHub: [lejakjak](https://github.com/lejakjak)

## Tentang Proyek

Proyek ini dikembangkan untuk memenuhi Capstone Project KSM AIoT UPN Veteran Jakarta 2026 dengan jalur gabungan Retrieval-Augmented Generation (RAG) dan Model Context Protocol (MCP).

## Hasil Pengujian

### 1. Pertanyaan Normal (RAG + MCP)

![Pengujian RAG dan MCP](assets/screenshots/normal.png)

### 2. Informasi Tidak Tersedia

![Pengujian informasi tidak tersedia](assets/screenshots/missing-information.png)

### 3. Pertanyaan di Luar Cakupan

![Pengujian out-of-scope](assets/screenshots/out-of-scope.png)
