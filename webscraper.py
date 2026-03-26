import requests
from bs4 import BeautifulSoup

# Standard headers to fetch a website
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}


def fetch_website_contents(url):
    """
    Return the title and cleaned text content of the website at the given URL.
    Limit output to 2,000 characters.
    """
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.content, "html.parser")

    # Get title
    title = soup.title.string.strip() if soup.title else "No title found"

    # Remove unwanted tags
    if soup.body:
        for tag in soup.body(["script", "style", "img", "input"]):
            tag.decompose()
        text = soup.body.get_text(separator="\n", strip=True)
    else:
        text = ""

    # Return combined title + text
    return (title + "\n\n" + text)[:2000]


def fetch_website_links(url):
    """
    Return all valid href links on the website at the given URL.
    """
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.content, "html.parser")

    # Extract links that have href
    links = [a.get("href") for a in soup.find_all("a", href=True)]
    return links