# Import necessary libraries
import requests  # For making HTTP requests to the webpage
from bs4 import BeautifulSoup  # For parsing the HTML content
import json  # For handling the JSON data format
from urllib.parse import urlparse # For easily extracting parts of a URL

# --- Helper Functions ---

def get_slug_from_url(url):
    """Extracts the last part of the URL path to use as a 'slug'."""
    return urlparse(url).path.rstrip("/").split("/")[-1]

# --- Core Scraping Logic ---

def extract_blog_data(url):
    """
    Scrapes a single blog post URL to extract key information.
    Handles potential errors gracefully.
    """
    try:
        print(f"Scraping: {url}")
        # Fetch the webpage with a 10-second timeout to prevent indefinite hanging
        res = requests.get(url, timeout=10)
        res.raise_for_status()  # Raises an error if the request was unsuccessful (e.g., 404 Not Found)
        
        soup = BeautifulSoup(res.text, 'html.parser')

        # --- Data Extraction ---

        # Helper to find meta tags, which contain important SEO and page info
        def get_meta(prop_name):
            tag = soup.find("meta", property=prop_name)
            return tag["content"].strip() if tag and "content" in tag.attrs else ""

        meta_title = get_meta("og:title")
        meta_description = get_meta("og:description")
        banner_image = get_meta("og:image")

        # The final title is prioritized from the meta tag, as it's often cleaner
        title = meta_title or soup.title.string or "Untitled"

        # Use the helper to get a clean slug from the URL
        slug = get_slug_from_url(url)

        # To make the scraper robust, it checks a list of common class names for blog content.
        # This makes the script adaptable to different website structures.
        content_div = None
        candidate_selectors = ["div.blog_content", "div.blog-content", "article.post-content", "div.entry-content", "article"]
        for selector in candidate_selectors:
            content_div = soup.select_one(selector)
            if content_div:
                break
        
        # Store the full HTML of the content section
        content_html = str(content_div) if content_div else ""
        
        # Extract a plain-text description from the first paragraph of the content
        description = ""
        if content_div:
            first_para = content_div.find("p")
            if first_para:
                description = first_para.get_text(strip=True)

        # --- Compile the Results ---
        # Data is organized into a dictionary for clean, structured output.
        return {
            "title": title,
            "slug": slug,
            "content_html": content_html,
            "banner_image": banner_image,
            "short_description": description,
            "meta_title": meta_title,
            "meta_description": meta_description
        }

    except requests.exceptions.RequestException as e:
        print(f"[ERROR] Failed to fetch {url}: {e}")
        return None
    except Exception as e:
        print(f"[ERROR] An unexpected error occurred for {url}: {e}")
        return None

# --- Main Execution ---

if __name__ == "__main__":
    # List of URLs to be scraped
    urls_to_scrape = [
        "https://www.hindwareappliances.com/blogs/creative-kitchen-chimney-design-ideas/",
        "https://www.hindwareappliances.com/dishwasher/5-best-tips-for-choosing-the-right-dishwasher/",
        "https://www.hindwareappliances.com/dishwasher/6-reasons-why-every-indian-kitchen-needs-a-dishwasher/"
    ]

    all_scraped_data = []
    for url in urls_to_scrape:
        data = extract_blog_data(url)
        if data:
            all_scraped_data.append(data)

    # Save the final compiled data to a JSON file
    output_filename = "hindware_blog_data.json"
    with open(output_filename, "w", encoding="utf-8") as f:
        json.dump(all_scraped_data, f, ensure_ascii=False, indent=4)

    print(f"✅ DONE! Scraped data for {len(all_scraped_data)} URLs saved to {output_filename}")