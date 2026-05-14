import sys
import subprocess
from utils.extract import scrape_fashion
from utils.transform import transform_to_DataFrame, transform_data
from utils.load import store_to_postgree, store_to_flat_csv, store_to_google_sheets

def main():
    """Fungsi utama untuk keseluruhan proses"""
    BASE_URL = 'https://fashion-studio.dicoding.dev'
    db_url = 'Your DB URL'
    spreadsheets_id = 'Your Speadsheets Id'
    service_account_file = './google-sheets-api.json'
    range_sheet = 'Sheet1!A2'
    all_fashion_data = scrape_fashion(BASE_URL)
    if all_fashion_data:
        try:
            # Menyimpan dalam dalam bentuk DataFrame
            DataFrame = transform_to_DataFrame(all_fashion_data)
            # Melakukan transformasi data
            DataFrame = transform_data(DataFrame, 17500)
            # Menyimpan data ke flat file csv
            store_to_flat_csv(DataFrame, 'product.csv')
            # Menyimpan data ke PostgreSQL
            store_to_postgree(DataFrame, db_url)
            # Menyimpan data ke Google Sheets
            store_to_google_sheets(
                DataFrame,
                spreadsheets_id,
                range_sheet,
                service_account_file
            )
        except Exception as e:
            print(f"Terjadi kesalahan dalam proses: {e}")

    else:
        print("Tidak ada data ditemukan")


if __name__ == "__main__":
    main()