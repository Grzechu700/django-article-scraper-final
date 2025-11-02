#!/usr/bin/env python
"""
Scrape a single article - to be called as subprocess
Usage: python scrape_single.py <url>
"""
import os
import sys
import django
from urllib.parse import urlparse

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from articles.models import Article
from articles.scrapers.scraper_factory import get_scraper_for_url


def scrape_single_article(url):
    """Scrape and save a single article"""
    try:
        parsed = urlparse(url)
        if not all([parsed.scheme, parsed.netloc]):
            print(f"[ERROR] Invalid URL format: {url}")
            return False
    except Exception as e:
        print(f"[ERROR] URL validation failed: {e}")
        return False

    try:
        if Article.objects.filter(source_url=url).exists():
            print(f"[SKIP] Already exists: {url}")
            return True

        scraper = get_scraper_for_url(url)
        data = scraper.scrape_article(url)

        Article.objects.create(**data)
        print(f"[SUCCESS] Scraped: {url}")
        return True

    except Exception as e:
        print(f"[ERROR] {url} - {e}")
        return False


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python scrape_single.py <url>")
        sys.exit(1)

    url = sys.argv[1]
    success = scrape_single_article(url)
    sys.exit(0 if success else 1)