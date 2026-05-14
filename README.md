# Panduan Menjalankan Project ETL

## Persiapan lingkungan
1. Buat environment Python baru, misalnya menggunakan virtualenv.
2. Install dependensi dengan perintah:

```bash
pip install -r requirements.txt
```

## Struktur proyek
- `main.py`: entry point untuk menjalankan seluruh alur ETL.
- `utils/extract.py`: modul untuk mengambil data dari web.
- `utils/transform.py`: modul untuk membersihkan dan mengubah data ke bentuk DataFrame.
- `utils/load.py`: modul untuk menyimpan data ke CSV, PostgreSQL, dan Google Sheets.
- `tests/`: folder berisi unit test untuk setiap modul.

## Menjalankan ETL
1. Pastikan database PostgreSQL dan Google Sheets tersedia jika ingin menyimpan ke kedua tujuan tersebut.
2. Sesuaikan konfigurasi di `main.py` jika perlu:
   - `db_url` untuk koneksi PostgreSQL.
   - `spreadsheets_id`, `service_account_file`, dan `range_sheet` untuk Google Sheets.
3. Jalankan:

```bash
python main.py
```

## Menjalankan pengujian
Untuk menjalankan semua test unit beserta laporan coverage:

```bash
python -m pytest tests/ --cov=utils --cov-report=term-missing
```

## Catatan
- Jika tidak ingin menggunakan PostgreSQL atau Google Sheets, Anda dapat mematikan atau mengubah bagian pemanggilan load di `main.py`.
- File output CSV akan berada di folder `csv/`, misalnya `csv/product.csv`.
