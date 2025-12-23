import pytest
from jina_reader import download_markdown_logic

def test_integration_minsearch_content():
    """
    Integration test that calls the real Jina Reader API to fetch
    the content of the minsearch repository.
    """
    url = "https://github.com/alexeygrigorev/minsearch"
    result = download_markdown_logic(url)
    
    # Basic validation
    assert "Error downloading content" not in result
    
    char_count = len(result)
    print(f"\nRetrieved {char_count} characters for {url}")
    
    # Ensure we got a substantial amount of content
    assert char_count > 1000
    assert "minsearch" in result.lower()
    
    # Check for specific expected content (e.g., repository name or description)
    assert "alexeygrigorev" in result.lower()

if __name__ == "__main__":
    # If run directly, just execute the logic
    print(f"Character count: {len(download_markdown_logic('https://github.com/alexeygrigorev/minsearch'))}")
