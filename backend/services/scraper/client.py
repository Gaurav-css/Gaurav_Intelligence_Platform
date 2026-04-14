import logging
from urllib.parse import urlparse

from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

logger = logging.getLogger(__name__)


def scrape_book_payload(source_url: str) -> dict:
    """
    Enterprise-grade web scraper utilizing Selenium headless browser 
    and BeautifulSoup for robust metadata extraction.
    
    Args:
        source_url (str): The URL of the book details page to scrape.
        
    Returns:
        dict: A dictionary containing standardized book metadata.
    """
    if not source_url.startswith(("http://", "https://")):
        logger.error(f"Invalid URL schema provided: {source_url}")
        raise ValueError("Provided URL must use HTTP or HTTPS schema.")

    parsed = urlparse(source_url)
    metadata = {
        "title": "Unknown Title",
        "author": "Unknown Author",
        "description": "",
        "book_url": source_url,
        "rating": None,
        "reviews_count": 0,
        "image_url": "",
        "source_site": parsed.netloc or "manual",
    }

    # Configure headless Chrome browser
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")
    
    # Modern websites block requests missing a User-Agent
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")

    driver = None
    try:
        # Selenium Manager handles the chromedriver automatically in Selenium 4+
        driver = webdriver.Chrome(options=options)
        driver.set_page_load_timeout(30)
        
        logger.info(f"Initiating scrape for: {source_url}")
        driver.get(source_url)
        
        # Parse the dynamically rendered HTML
        soup = BeautifulSoup(driver.page_source, "html.parser")
        
        # Extract Title (Prioritize Open Graph -> Title tag -> Fallback)
        og_title = soup.find("meta", property="og:title")
        if og_title and og_title.get("content"):
            metadata["title"] = str(og_title["content"]).strip()
        elif soup.title and soup.title.string:
            metadata["title"] = soup.title.string.strip()
            
        # Extract Image (Prioritize Open Graph)
        og_image = soup.find("meta", property="og:image")
        if og_image and og_image.get("content"):
            metadata["image_url"] = str(og_image["content"]).strip()
            
        # Extract Description (Prioritize Open Graph -> Meta description -> First long paragraph)
        og_desc = soup.find("meta", property="og:description")
        meta_desc = soup.find("meta", attrs={"name": "description"})
        
        if og_desc and og_desc.get("content"):
            metadata["description"] = str(og_desc["content"]).strip()
        elif meta_desc and meta_desc.get("content"):
            metadata["description"] = str(meta_desc["content"]).strip()
        else:
            # Fallback: Find the longest paragraph block as highly likely to be description/summary
            paragraphs = soup.find_all("p")
            longest_p = ""
            for p in paragraphs:
                text = p.get_text(strip=True)
                if len(text) > len(longest_p):
                    longest_p = text
            if len(longest_p) > 50:
                metadata["description"] = longest_p
                
    except WebDriverException as e:
        logger.error(f"WebDriver execution failed while scraping {source_url}: {str(e)}")
    except Exception as e:
        logger.error(f"Unexpected error during scraping {source_url}: {str(e)}")
    finally:
        if driver is not None:
            try:
                driver.quit()
            except Exception:
                pass
                
    return metadata
