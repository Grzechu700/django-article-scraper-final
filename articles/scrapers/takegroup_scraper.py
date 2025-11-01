from .base_scraper import BaseScraper


class TakeGroupScraper(BaseScraper):
    def _extract_title(self, page) -> str:
        element = page.locator("article h1")
        title = element.text_content()
        return title.strip()

    def _extract_content(self, page) -> str:
        element = page.locator("article div.p-8 > div")
        return element.inner_html()

    def _extract_publication_date(self, page) -> str:
        element = page.locator("article time")
        date = element.text_content()
        return date.strip()
