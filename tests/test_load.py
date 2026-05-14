import pytest
import sys
import os
import pandas as pd
import tempfile
import json
from unittest.mock import Mock, patch, MagicMock
from pathlib import Path

# Add utils to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'utils'))

from load import store_to_flat_csv, store_to_postgree, store_to_google_sheets


class TestStoreToFlatCsv:
    """Test cases untuk fungsi store_to_flat_csv"""

    def test_store_to_flat_csv_success(self):
        """Test store_to_flat_csv berhasil menyimpan file"""
        data = {
            'Product': ['Product 1', 'Product 2'],
            'Price_in_rupiah': [800000, 900000],
            'Rating': [4.5, 4.0],
            'Colors': [3, 2],
            'Size': ['M', 'L'],
            'Gender': ['Male', 'Female'],
            'Timestamp': ['2024-01-01T00:00:00', '2024-01-01T00:00:00']
        }
        df = pd.DataFrame(data)

        import tempfile
        import os
        temp_dir = tempfile.mkdtemp()
        original_cwd = os.getcwd()
        try:
            os.chdir(temp_dir)
            result = store_to_flat_csv(df, 'test_product.csv')
            
            csv_path = os.path.join('csv', 'test_product.csv')
            assert os.path.exists(csv_path)

            loaded_df = pd.read_csv(csv_path)
            assert len(loaded_df) == 2
            assert list(loaded_df.columns) == ['Product', 'Price_in_rupiah', 'Rating', 'Colors', 'Size', 'Gender', 'Timestamp']
        finally:
            os.chdir(original_cwd)
            import shutil
            shutil.rmtree(temp_dir, ignore_errors=True)


class TestStoreToPostgree:
    """Test cases untuk fungsi store_to_postgree"""

    @patch('load.create_engine')
    def test_store_to_postgree_connection_error(self, mock_create_engine):
        """Test store_to_postgree menangani error koneksi"""
        data = {'Product': ['Test']}
        df = pd.DataFrame(data)

        mock_create_engine.side_effect = Exception("Connection failed")

        store_to_postgree(df, 'postgresql://test')


class TestStoreToGoogleSheets:
    """Test cases untuk fungsi store_to_google_sheets"""

    @patch('load.Credentials')
    def test_store_to_google_sheets_auth_error(self, mock_credentials):
        """Test store_to_google_sheets menangani error autentikasi"""
        data = {'Product': ['Test']}
        df = pd.DataFrame(data)

        mock_credentials.from_service_account_file.side_effect = Exception("Auth failed")

        result = store_to_google_sheets(df, 'spreadsheet_id', 'Sheet1!A1', 'service_account.json')

        assert result is None