from abc import ABC, abstractmethod
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
import dateparser
import nest_asyncio


class BaseScraper(ABC):
    def scrape_article(self, url: str) -> dict:
        nest_asyncio.apply()
        playwright = None
        page = None

        try:
            playwright, page = self._fetch_page(url)
            title = self._extract_title(page)
            html_content = self._extract_content(page)
            raw_date = self._extract_publication_date(page)
            plain_text = self._clean_html_to_text(html_content)
            formatted_date = self._normalize_date(raw_date)
        finally:
            if page:
                page.context.browser.close()
            if playwright:
                playwright.stop()

        return {
            "title": title,
            "original_content": html_content,
            "plain_text_content": plain_text,
            "source_url": url,
            "publication_date": formatted_date,
        }

    def _clean_html_to_text(self, html_content: str) -> str:
        soup = BeautifulSoup(html_content, "html.parser")
        text = soup.get_text()
        stripped_text = text.strip()
        cleaned = " ".join(stripped_text.split())
        return cleaned

    def _normalize_date(self, date_string: str) -> str:
        """
        Converts a given date string into a standardized format.

        The function uses `dateparser` to handle various date formats and returns
        a formatted string in the form of "DD.MM.YYYY HH:MM:SS".
        If parsing fails (the date is invalid or unrecognized), it returns a
        default fallback date "01.01.2000 00:00:00".
        """

        date = dateparser.parse(date_string,
                                settings={
                                    "TIMEZONE": "UTC",
                                    "RETURN_AS_TIMEZONE_AWARE": False,
                                })

        if date is None:
            return "01.01.2000 00:00:00"

        return date.strftime("%d.%m.%Y %H:%M:%S")

    def _fetch_page(self, url: str):
        p = sync_playwright().start()
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url, timeout=60000)
        page.wait_for_load_state("networkidle", timeout=60000)
        return (p, page)

    @abstractmethod
    def _extract_title(self, page) -> str:
        pass

    @abstractmethod
    def _extract_content(self, page) -> str:
        pass

    @abstractmethod
    def _extract_publication_date(self, page) -> str:
        pass
