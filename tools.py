import requests
from bs4 import BeautifulSoup
from langchain.tools import tool


@tool
def fetch_webpage(url: str) -> str:
    """Fetch a website URL and extract its readable text content."""

    try:
        response = requests.get(url, timeout=15, headers={"User-Agent": "Mozilla/5.0"})

        response.raise_for_status()

        # Check response content type
        content_type = response.headers.get("Content-Type", "")

        if "text/html" not in content_type.lower():
            return "Error: The URL does not contain an HTML webpage."

        # Parse HTML
        soup = BeautifulSoup(response.content, "html.parser")

        # Remove unnecessary HTML elements
        unwanted_tags = [
            "script",
            "style",
            "nav",
            "footer",
            "header",
            "aside",
            "iframe",
            "noscript",
            "svg",
            "form",
        ]

        for element in soup(unwanted_tags):
            element.decompose()

        # Extract website title
        title = soup.title.get_text(strip=True) if soup.title else "No title"

        # Find the main content section
        main_content = (
            soup.find("article")
            or soup.find("div", role="main")
            or soup.find("main")
            or soup.body
        )
        # Extract readable text
        if main_content:
            content = main_content.get_text(separator=" ", strip=True)
        else:
            content = soup.get_text(separator=" ", strip=True)

        if not content:
            return "Error: No readable content found on this webpage."

        # Limit content size
        content = content[:12000]

        return f"Website Title: {title}\n\n" f"Website Content:\n{content}"

    except requests.Timeout:
        return "Error: Website request timed out. Please try again."

    except requests.HTTPError as error:
        return f"Error: Website returned an HTTP error: {error}"

    except requests.ConnectionError:
        return "Error: Could not connect to the website."

    except requests.RequestException as error:
        return f"Error fetching website: {error}"


if __name__ == "__main__":
    result = fetch_webpage.invoke({"url": "https://docs.python.org/3/"})

    print(result)
