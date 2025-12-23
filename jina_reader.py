from fastmcp import FastMCP
import requests

# Initialize FastMCP server
mcp = FastMCP("JinaReader")

def download_markdown_logic(url: str) -> str:
    """
    Core logic for downloading markdown content.
    """
    jina_url = f"https://r.jina.ai/{url}"
    
    try:
        response = requests.get(jina_url)
        response.raise_for_status()
        return response.text
    except requests.RequestException as e:
        return f"Error downloading content: {str(e)}"

@mcp.tool()
def download_markdown(url: str) -> str:
    """
    Downloads the content of any web page as markdown using the Jina Reader service.
    
    Args:
        url: The URL of the web page to download.
    """
    return download_markdown_logic(url)

if __name__ == "__main__":
    mcp.run()
