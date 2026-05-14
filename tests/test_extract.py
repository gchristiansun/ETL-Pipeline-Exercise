import pytest
import sys
import os
import requests
from unittest.mock import Mock, patch, MagicMock
from datetime import datetime

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'utils'))

from extract import fetching_content, extract_fashion_data, scrape_fashion


class TestFetchingContent:
    """Test cases untuk fungsi fetching_content"""
    
    @patch('requests.Session')
    def test_fetching_content_success(self, mock_session):
        """Test fetching_content berhasil mengambil konten"""
        mock_response = Mock()
        mock_response.content = b'<html>test</html>'
        mock_response.raise_for_status.return_value = None
        
        mock_session_instance = Mock()
        mock_session_instance.get.return_value = mock_response
        mock_session.return_value = mock_session_instance
        
        result = fetching_content('http://example.com')
        assert result is not None
        assert result == b'<html>test</html>'


class TestExtractFashionData:
    """Test cases untuk fungsi extract_fashion_data"""
    
    pass


class TestScrapeFashion:
    """Test cases untuk fungsi scrape_fashion"""
    
    @patch('extract.fetching_content')
    def test_scrape_fashion_success(self, mock_fetching):
        """Test scrape_fashion berhasil"""
        mock_fetching.return_value = b'<html><div class="product">test</div></html>'
        
        result = scrape_fashion('http://example.com', 1)
        assert isinstance(result, list)