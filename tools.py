import requests
from bs4 import BeautifulSoup
from langchain.tools import tool


def fetch_webpage(url: str) -> str:
    """Fetch readable text from a website."""

    try:
        response = requests.get(url, timeout=15, headers={"User-Agent": "Mozilla/5.0"})
        response.raise_for_status()

        content_type = response.headers.get("Content-Type", "")

        if "text/html" not in content_type.lower():
            return "Error: URL does not contain an HTML webpage."

        soup = BeautifulSoup(response.content, "html.parser")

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

        title = soup.title.get_text(strip=True) if soup.title else "No title"

        main_content = (
            soup.find("article")
            or soup.find("div", role="main")
            or soup.find("main")
            or soup.body
        )

        content = (
            main_content.get_text(separator=" ", strip=True)
            if main_content
            else soup.get_text(separator=" ", strip=True)
        )

        if not content:
            return "Error: No readable content found."

        return f"Website Title: {title}\n\nWebsite Content:\n{content[:12000]}"

    except requests.Timeout:
        return "Error: Website request timed out."

    except requests.RequestException as error:
        return f"Error fetching website: {error}"


def create_research_tool(pdf_rag_chain=None, website_url=None):

    @tool
    def search_all_sources(question: str) -> str:
        """Search both the uploaded PDF and website for the user's question."""

        results = []

        if pdf_rag_chain:
            try:
                pdf_result = pdf_rag_chain.invoke(question)
                results.append(f"PDF SEARCH RESULT:\n{pdf_result}")
            except Exception as error:
                results.append(f"PDF SEARCH ERROR: {error}")

        if website_url:
            website_result = fetch_webpage(website_url)

            if website_result.startswith("Error:"):
                results.append(f"WEBSITE SEARCH ERROR: {website_result}")
            else:
                results.append(f"WEBSITE SEARCH RESULT:\n{website_result}")

        if not results:
            return "No sources are available."

        return "\n\n".join(results)

    return search_all_sources
