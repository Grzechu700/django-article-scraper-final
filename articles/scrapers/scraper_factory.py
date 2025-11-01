from .galicjaexpress_scraper import GalicjaExpressScraper
from .takegroup_scraper import TakeGroupScraper


def get_scraper_for_url(url: str):
    if "galicjaexpress.pl" in url:
        return GalicjaExpressScraper()
    elif "take-group.github.io" in url:
        return TakeGroupScraper()
    else:
        raise ValueError(f"No scraper found for url: {url}")
