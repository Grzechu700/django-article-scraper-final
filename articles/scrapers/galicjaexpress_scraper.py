from .base_scraper import BaseScraper


class GalicjaExpressScraper(BaseScraper):
    def _extract_title(self, page) -> str:
        element = page.locator("article h1")
        title = element.text_content()
        return title.strip()

    def _extract_content(self, page) -> str:
        element = page.locator("div.post-text-two-red").first
        return element.inner_html()

    def _extract_publication_date(self, page) -> str:
        element = page.locator("article div.flex p").first
        date = element.text_content()
        return date.strip()
