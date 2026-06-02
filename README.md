# Konsultan Finansial UMKM (MCP + Gemini)

Sistem asisten pintar yang membantu UMKM dalam menghitung Harga Pokok Penjualan (HPP), menentukan harga jual berdasarkan margin, dan melakukan analisis kompetitor secara otomatis menggunakan protokol MCP (Model Context Protocol).

## Arsitektur Sistem

- **Agent Layer (`agent/agent.py`)**: Menggunakan Gemini-3-Flash untuk memproses instruksi pengguna dan mengambil keputusan finansial.
- **MCP Server (`mcpserver/main.py`)**: Menyediakan tools fungsional (kalkulasi HPP & database benchmark) yang dapat dipanggil oleh Agent.
- **Data Layer**: SQLite (`umkm_data.db`) yang menyimpan data bahan baku dan harga pasar.

## Prasyarat

- Python 3.10 atau lebih baru.
- API Key Google AI Studio (Gemini).
- Library yang diperlukan:
  ```bash
  pip install fastmcp google-adk
  ```

## Panduan Menjalankan

### 1. Konfigurasi Environment
Set variabel lingkungan berikut di terminal Anda:
```bash
# macOS / Linux
export GOOGLE_API_KEY="MASUKKAN_API_KEY_ANDA"
export MCP_SERVER_URL="http://localhost:9000/mcp"

# Windows (PowerShell)
$env:GOOGLE_API_KEY="MASUKKAN_API_KEY_ANDA"
$env:MCP_SERVER_URL="http://localhost:9000/mcp"
```

### 2. Jalankan MCP Server
Buka terminal, masuk ke direktori server, dan jalankan:
```bash
cd mcpserver
python main.py
```
Server akan berjalan di `http://localhost:9000`. Pastikan terminal ini tetap terbuka.

### 3. Jalankan AI Agent
Buka terminal baru, masuk ke direktori agent, dan jalankan:
```bash
cd agent
adk web agent.py
```
Akses antarmuka web melalui URL yang muncul di terminal (biasanya `localhost:8000`).

## Panduan Penggunaan

Setelah aplikasi terbuka di browser, Anda dapat mencoba skenario berikut:
1. **Kalkulasi HPP**: *"Saya ingin menjual Nasi Ayam. Bahannya: Ayam 150g, Beras 100g, Kemasan Box 1. Berapa HPP-nya?"*
2. **Strategi Harga**: *"Berdasarkan bahan tadi, berapa harga jual jika saya ingin untung (margin) 45%?"*
3. **Analisis Pasar**: *"Apakah harga tersebut bersaing jika saya jualan di Surabaya?"*

## Troubleshooting

| Masalah | Solusi |
| :--- | :--- |
| Agent tidak bisa konek | Pastikan MCP Server sudah berjalan di port 9000. |
| Bahan tidak ditemukan | Cek daftar bahan di `init_db()` pada file `main.py`. |
| Error API Key | Pastikan `GOOGLE_API_KEY` sudah ter-export dengan benar di terminal tempat menjalankan Agent. |

---
*Dibuat untuk tutorial Implementasi AI Agent & MCP Server.*