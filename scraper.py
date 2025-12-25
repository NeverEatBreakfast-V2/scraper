// ===============================================
// BASIC SCRAPER TEMPLATE
// ===============================================

import requests
from bs4 import BeautifulSoup
from urllib.robotparser import RobotFileParser

// -----------------------------------------------
// //instructions: Check robots.txt before scraping
// -----------------------------------------------
def can_scrape(url):
    from urllib.parse import urlparse
    parsed = urlparse(url)
    robots_url = f"{parsed.scheme}://{parsed.netloc}/robots.txt"

    rp = RobotFileParser()
    rp.set_url(robots_url)

    try:
        rp.read()
        return rp.can_fetch("*", url)
    except:
        return False

// ---------------------------------------------------------
// //user input
// ---------------------------------------------------------
def scrape_with_inputs(base_url, path, css_selector):
    // Build full URL from user inputs
    url = f"{base_url.rstrip('/')}/{path.lstrip('/')}"

    if not can_scrape(url):
        print("Scraping not allowed by robots.txt")
        return None

    // Send request
    response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
    soup = BeautifulSoup(response.text, "html.parser")

    // Extract elements
    results = [el.get_text(strip=True) for el in soup.select(css_selector)]
    return results

// ---------------------------------------------------------
// //instructions: Example usage with user‑provided values
// ---------------------------------------------------------
if __name__ == "__main__":
    print("Enter base URL (e.g., https://example.com):")
    base = input("> ")

    print("Enter page path (e.g., /blog or products/page1):")
    path = input("> ")

    print("Enter CSS selector (e.g., h2, .title, #main p):")
    selector = input("> ")

    data = scrape_with_inputs(base, path, selector)

    print("\nScraped Results:")
    print(data)
