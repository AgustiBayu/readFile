# Membaca File Excel dan Implementasi ETL
Proyek ini adalah pipeline ETL (Extract, Transform, Load) sederhana yang dirancang untuk mengolah data dari format Excel menjadi struktur database relasional (PostgreSQL). Proyek ini menggunakan prinsip Clean Architecture sederhana untuk memisahkan logika pengambilan, pembersihan, dan pemuatan data.
![GitHub Logo](https://i.ytimg.com/vi/98P9miPwttE/maxresdefault.jpg)

## 🚀 Fitur Utama
* **Modular Design:** Logika terpisah antara Extract, Transform, dan Load untuk kemudahan maintenance.

* **Dynamic Configuration:** Pengaturan file path dan database terpusat di config.yaml.

* **Database Ready:** Transformasi data menjadi bentuk Star Schema (dimensi dan fakta) siap pakai untuk database PostgreSQL.

## 📂 Struktur Proyek
```bash
├── data/               # Lokasi penyimpanan data (Raw, Staging, Final)
├── src/                # Kode sumber utama
│   ├── extract.py      # Pengambilan data dari Excel
│   ├── transform.py    # Pembersihan dan pembentukan dimensi/fakta
│   ├── load.py         # Pemuatan data ke PostgreSQL
│   └── utils.py        # Helper untuk membaca konfigurasi
├── config.yaml         # File konfigurasi sistem
├── main.py             # Entry point untuk menjalankan pipeline
└── requirements.txt    # Daftar library yang diperlukan
```
## 🛠️ Cara Menjalankan
1. **Clone Repositori**
    ```bash
    https://github.com/AgustiBayu/readFile.git
    ```
2. **Buat dan aktifkan Virtual Environment**
    ```bash
    # Untuk Linux/macOS
    python -m venv venv
    source venv/bin/activate

    # Untuk Windows
    python -m venv venv
    .\venv\Scripts\activate
    ```

3. **Install dependencies**
    ```bash
    pip install -r requirements.txt
    ```
4. **Konfigurasi**
Sesuaikan config.yaml dengan lokasi file data dan detail database Anda.

5. **Jalankan Pipeline:**
    ```bash
    python main.py
    ```