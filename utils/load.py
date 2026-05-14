import os
from sqlalchemy import create_engine
from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build

def store_to_postgree(data, db_url):
    """Fungsi untuk menyimpan data ke dalam PostgreSQL"""
    try:
        engine = create_engine(db_url)

        with engine.connect() as con:
            data.to_sql('fashiontoscrap', con=con, if_exists='append', index=False)
            print("Data berhasil ditambahkan")

    except Exception as e:
        print(f"Terjadi kesalahan saat menyimpan data: {e}")

def store_to_flat_csv(data, name):
    """Fungsi untuk menyimpan data ke dalam bentul flat file csv, menerima 2 parameter, data dan nama file csv"""
    try:
        folder = 'csv'
        os.makedirs(folder, exist_ok=True)
        data.to_csv(f'{folder}/{name}', index=False)
        print(f"Berhasil membuat flat file {name}")

    except Exception as e:
        print(f"Gagal membuat file csv: {e}")

def store_to_google_sheets(
        data,
        spreadsheet_id,
        range_name,
        service_account_file
):
    """Memngirim DataFrame ke Google Sheets"""
    try:
        scopes = [
            'https://www.googleapis.com/auth/spreadsheets'
        ]
        credential = Credentials.from_service_account_file(
            service_account_file,
            scopes=scopes
        )
        service = build(
            'sheets',
            'v4',
            credentials = credential
        )
        sheet = service.spreadsheets()

        values = data.values.tolist()

        body = {
            'values': values
        }

        result = sheet.values().update(
            spreadsheetId=spreadsheet_id,
            range=range_name,
            valueInputOption='RAW',
            body=body
        ).execute()

        print("Data berhasil dikirim ke Google Sheets")

        return result
    
    except Exception as e:
        print(f"Gagal mengirim ke Google Sheets: {e}")
        return None

