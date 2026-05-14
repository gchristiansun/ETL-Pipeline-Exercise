import pytest
import sys
import os
import pandas as pd
import numpy as np
from datetime import datetime

# Add utils to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'utils'))

from transform import transform_to_DataFrame, transform_data


class TestTransformToDataFrame:
    """Test cases untuk fungsi transform_to_DataFrame"""
    
    def test_transform_to_dataframe_success(self):
        """Test transform_to_DataFrame berhasil mengkonversi list ke DataFrame"""
        data = [
            {
                'Product': 'Product 1',
                'Price': '$50',
                'Rating': '⭐4.5 / 5',
                'Colors': '3 Colors',
                'Size': 'Size: M',
                'Gender': 'Gender: Male',
                'Timestamp': datetime.now().isoformat()
            },
            {
                'Product': 'Product 2',
                'Price': '$60',
                'Rating': '⭐4.0 / 5',
                'Colors': '2 Colors',
                'Size': 'Size: L',
                'Gender': 'Gender: Female',
                'Timestamp': datetime.now().isoformat()
            }
        ]
        
        df = transform_to_DataFrame(data)
        
        assert df is not None
        assert isinstance(df, pd.DataFrame)
        assert len(df) == 2
        assert list(df.columns) == ['Product', 'Price', 'Rating', 'Colors', 'Size', 'Gender', 'Timestamp']
    
    def test_transform_to_dataframe_empty_list(self):
        """Test transform_to_DataFrame dengan list kosong"""
        df = transform_to_DataFrame([])
        
        assert df is not None
        assert isinstance(df, pd.DataFrame)
        assert len(df) == 0
    
    def test_transform_to_dataframe_none(self):
        """Test transform_to_DataFrame dengan None"""
        df = transform_to_DataFrame(None)
        
        assert df is not None
        assert isinstance(df, pd.DataFrame)
        assert len(df) == 0


class TestTransformData:
    """Test cases untuk fungsi transform_data"""
    
    def test_transform_data_success(self):
        """Test transform_data berhasil mentransform data"""
        data = {
            'Product': ['Product 1', 'Product 2'],
            'Price': ['$50', '$60'],
            'Rating': ['⭐4.5 / 5', '⭐4.0 / 5'],
            'Colors': ['3 Colors', '2 Colors'],
            'Size': ['Size: M', 'Size: L'],
            'Gender': ['Gender: Male', 'Gender: Female'],
            'Timestamp': [datetime.now().isoformat(), datetime.now().isoformat()]
        }
        df = pd.DataFrame(data)
        exchange_rate = 15000
        
        result = transform_data(df, exchange_rate)
        
        assert result is not None
        assert isinstance(result, pd.DataFrame)
        assert len(result) == 2
        assert 'Price_in_dolar' in result.columns
        assert 'Price_in_rupiah' in result.columns
        assert 'Price' not in result.columns
        assert result['Price_in_dolar'].iloc[0] == 50.0
        assert result['Price_in_rupiah'].iloc[0] == 750000
        assert result['Rating'].iloc[0] == 4.5
        assert result['Colors'].iloc[0] == 3
        assert result['Size'].iloc[0] == 'M'
        assert result['Gender'].iloc[0] == 'Male'
    
    def test_transform_data_with_invalid_price(self):
        """Test transform_data menangani price invalid"""
        data = {
            'Product': ['Product 1', 'Product 2'],
            'Price': ['$50', 'invalid'],
            'Rating': ['⭐4.5 / 5', '⭐4.0 / 5'],
            'Colors': ['3 Colors', '2 Colors'],
            'Size': ['Size: M', 'Size: L'],
            'Gender': ['Gender: Male', 'Gender: Female'],
            'Timestamp': [datetime.now().isoformat(), datetime.now().isoformat()]
        }
        df = pd.DataFrame(data)
        exchange_rate = 15000
        
        result = transform_data(df, exchange_rate)
        
        assert len(result) == 1
        assert result['Product'].iloc[0] == 'Product 1'
    
    def test_transform_data_with_invalid_rating(self):
        """Test transform_data menangani rating invalid"""
        data = {
            'Product': ['Product 1', 'Product 2'],
            'Price': ['$50', '$60'],
            'Rating': ['⭐4.5 / 5', 'invalid'],
            'Colors': ['3 Colors', '2 Colors'],
            'Size': ['Size: M', 'Size: L'],
            'Gender': ['Gender: Male', 'Gender: Female'],
            'Timestamp': [datetime.now().isoformat(), datetime.now().isoformat()]
        }
        df = pd.DataFrame(data)
        exchange_rate = 15000
        
        result = transform_data(df, exchange_rate)
        
        assert len(result) == 1
        assert result['Product'].iloc[0] == 'Product 1'
    
    def test_transform_data_drop_duplicates(self):
        """Test transform_data menghapus duplikat"""
        data = {
            'Product': ['Product 1', 'Product 1'],
            'Price': ['$50', '$50'],
            'Rating': ['⭐4.5 / 5', '⭐4.5 / 5'],
            'Colors': ['3 Colors', '3 Colors'],
            'Size': ['Size: M', 'Size: M'],
            'Gender': ['Gender: Male', 'Gender: Male'],
            'Timestamp': [datetime.now().isoformat(), datetime.now().isoformat()]
        }
