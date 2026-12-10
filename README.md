# ⚡ BRKH STORE.ID — Smart Top Up Game dengan Integrasi Google Gemini AI

Aplikasi web statis katalog layanan *Top Up Game*, *Joki Rank*, dan *Jual Beli Akun* yang terintegrasi dengan **Google Gemini API (`gemini-3.5-flash`)** sebagai asisten rekomendasi paket otomatis. Proyek ini dibangun menggunakan **Python Flask** tanpa koneksi database eksternal untuk memenuhi tugas Ujian Akhir Semester (UAS) mata kuliah *Integrate Application with AI*.

---

## ✨ Fitur Utama
1. **Smart Package Advisor (Integrasi Gemini AI):** Menganalisis kebutuhan atau *budget* pelanggan dalam bahasa alami dan memberikan rekomendasi paket terbaik berdasarkan katalog yang tersedia.
2. **Auto-Select Form Order (Structured JSON Output):** Respons dari Gemini AI dikembalikan dalam format JSON terstruktur sehingga sistem secara otomatis memilihkan item yang direkomendasikan pada formulir pemesanan.
3. **Katalog Layanan Statis & Generator Invoice Instan:** Menampilkan daftar layanan game beserta pembuatan kode invoice otomatis saat pelanggan melakukan pemesanan.
4. **Keamanan API Key:** Menggunakan variabel lingkungan (`.env`) dan `.gitignore` agar kredensial API tidak terekspos di repositori publik.

---

## 🎯 Manfaat Aplikasi
- **Bagi Pelanggan:** Mempermudah pengambilan keputusan dalam memilih kombinasi item *top up* atau layanan joki yang paling hemat sesuai *budget* tanpa harus menghitung manual.
- **Bagi Pemilik Toko:** Meningkatkan potensi konversi penjualan melalui asisten virtual 24 jam yang memberikan saran produk secara akurat dan interaktif.

---

## 🔄 Alur Kerja Sistem (Workflow)
1. **Input Pengguna:** Pelanggan mengetikkan pertanyaan, kebutuhan game, atau *budget* pada kolom *Smart Package Advisor* di halaman utama (`index.html`).
2. **Pemrosesan Backend (`app.py` & `ai_service.py`):** Frontend mengirim permintaan melalui `Fetch API` (POST `/api/rekomendasi`) ke server lokal Flask. Backend menggabungkan input pengguna dengan data katalog statis (`catalog_data.py`) sebagai *system context*.
3. **Inferensi AI (Google Gemini API):** Model `gemini-3.5-flash` memproses konteks tersebut dan mengembalikan respons dalam format JSON (`recommended_id`, `penjelasan`, dan `estimasi_total`).
4. **Output & Otomatisasi UI:** Frontend menampilkan penjelasan rekomendasi AI sekaligus secara otomatis mengubah pilihan dropdown pada *Form Pemesanan* sesuai `recommended_id`.

---

## 🛠️ Cara Menjalankan di Server Lokal
1. **Clone repositori ini:**
   ```bash
   git clone
   [https://github.com/bapakarip/brkh-store-ai-uas.git](https://github.com/bapakarip/brkh-store-ai-uas.git)
   cd brkh_store_ai_uas

    
## 📸 Dokumentasi Aplikasi
### 1. Rekomendasi Paket Otomatis (Gemini AI)
![Demo Rekomendasi AI](assets/demo-ai.png)

### 2. Pembuatan Invoice Instan
![Demo Invoice](assets/demo-invoice.png)
