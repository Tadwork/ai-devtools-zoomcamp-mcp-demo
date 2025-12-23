import os
import zipfile
import requests
from minsearch import Index

# Constants
ZIP_URL = "https://github.com/jlowin/fastmcp/archive/refs/heads/main.zip"
ZIP_FILENAME = "fastmcp.zip"

def download_zip():
    """Download the FastMCP zip file if it doesn't exist."""
    if not os.path.exists(ZIP_FILENAME):
        print(f"Downloading {ZIP_URL}...")
        response = requests.get(ZIP_URL)
        with open(ZIP_FILENAME, 'wb') as f:
            f.write(response.content)
        print("Download complete.")
    else:
        print(f"{ZIP_FILENAME} already exists, skipping download.")

def load_documents_from_zip():
    """Iterate over the zip file and extract md/mdx content."""
    docs = []
    with zipfile.ZipFile(ZIP_FILENAME, 'r') as z:
        for info in z.infolist():
            if info.is_dir():
                continue
            
            filename = info.filename
            if filename.endswith(('.md', '.mdx')):
                # Remove the first part of the path (e.g., "fastmcp-main/")
                parts = filename.split('/')
                if len(parts) > 1:
                    clean_filename = '/'.join(parts[1:])
                else:
                    clean_filename = filename
                
                with z.open(info) as f:
                    content = f.read().decode('utf-8', errors='ignore')
                    docs.append({
                        "filename": clean_filename,
                        "content": content
                    })
    return docs

def create_index(docs):
    """Index the documents with minsearch."""
    index = Index(
        text_fields=["content"],
        keyword_fields=["filename"]
    )
    index.fit(docs)
    return index

def search(index, query, limit=5):
    """Retrieve the most relevant documents."""
    results = index.search(query, num_results=limit)
    return results

if __name__ == "__main__":
    download_zip()
    documents = load_documents_from_zip()
    print(f"Loaded {len(documents)} documents.")
    
    search_index = create_index(documents)
    
    # Test queries
    test_queries = ["demo"]
    
    for q in test_queries:
        print(f"\n--- Searching for: '{q}' ---")
        results = search(search_index, q)
        for i, res in enumerate(results, 1):
            snippet = res['content'][:100].replace('\n', ' ')
            print(f"{i}. {res['filename']} (Content snippet: {snippet}...)")
