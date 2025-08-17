# Simple Blog Scraping Script

This Python script is a demonstration of a web scraper designed to extract key information from blog articles. It is built to be robust, adaptable, and provide structured data as output.

## Features

- **Dynamic Content Discovery:** The script doesn't rely on a single, fixed class name. It intelligently searches for common content containers (`.blog-content`, `article`, etc.) to find the main text.
- **Comprehensive Data Extraction:** It pulls not just the main content, but also essential metadata like the SEO title, meta description, and banner image.
- **Structured JSON Output:** All extracted data is saved into a clean, well-formatted JSON file, ready for use in a database or application.
- **Robust Error Handling:** The script includes `try...except` blocks to gracefully handle network errors or changes in website structure without crashing.

## How to Run

1.  **Install dependencies:**
    ```sh
    pip install -r requirements.txt
    ```

2.  **Execute the script:**
    ```sh
    python scrapper.py
    ```

3.  **Check the output:** A file named `hindware_blog_data.json` will be created with the scraped data.