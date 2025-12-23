import pytest
from jina_reader import download_markdown_logic
import requests

def test_download_markdown_success(mocker):
    # Mock requests.get
    mock_response = mocker.Mock()
    mock_response.status_code = 200
    mock_response.text = "# Mocked Markdown Content"
    mock_response.raise_for_status.return_value = None
    
    mocker.patch("requests.get", return_value=mock_response)
    
    url = "https://example.com"
    result = download_markdown_logic(url)
    
    # Verify requests.get was called with the correct Jina Reader URL
    requests.get.assert_called_once_with(f"https://r.jina.ai/{url}")
    assert result == "# Mocked Markdown Content"

def test_download_markdown_error(mocker):
    # Mock requests.get to raise an exception
    mocker.patch("requests.get", side_effect=requests.RequestException("Download failed"))
    
    url = "https://example.com"
    result = download_markdown_logic(url)
    
    assert "Error downloading content: Download failed" in result

def test_download_markdown_http_error(mocker):
    # Mock requests.get to return a 404 error
    mock_response = mocker.Mock()
    mock_response.status_code = 404
    mock_response.raise_for_status.side_effect = requests.HTTPError("404 Client Error")
    
    mocker.patch("requests.get", return_value=mock_response)
    
    url = "https://example.com"
    result = download_markdown_logic(url)
    
    assert "Error downloading content: 404 Client Error" in result
