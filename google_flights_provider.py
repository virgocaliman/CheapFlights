
"""
Provider that scrapes Google Flights search results using Playwright.

This provider builds a Google Flights query URL and attempts to
extract price values from the page. It is best-effort and may return
an empty list if selectors change or scraping is blocked.
"""

import re
import asyncio
from playwright.async_api import async_playwright
from typing import List, Dict, Any
from providers import FlightProvider
from rich.console import Console


class GoogleFlightsProvider(FlightProvider):
    """
    FlightProvider that scrapes Google Flights pages for prices.

    Note: scraping Google may be fragile and is subject to terms of
    service. This implementation is intentionally simple and focuses
    on extracting dollar amounts from visible text.
    """

    async def _fetch_price(self, url: str) -> List[Dict[str, Any]]:
        """
        Use Playwright to load the page and extract price integers.

        Returns a list of records with `price`, `carrier`, `origin`,
        `destination`, and `link`. If nothing is found or an error
        occurs an empty list is returned.
        """

        console = Console()

        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            page = await browser.new_page()

            try:
                # Provide a user-friendly spinner while the page loads.
                with console.status("[bold green]Loading Google Flights...", spinner="dots"):
                    await page.goto(url, timeout=15000)

                # Try multiple selectors to locate elements that may contain prices.
                selectors = [
                    "span[jscontroller]",
                    "div[aria-label*='$']",
                    "div[role='button']",
                ]

                elements = []
                for sel in selectors:
                    try:
                        await page.wait_for_selector(sel, timeout=5000)
                        elements = await page.query_selector_all(sel)
                        if elements:
                            break
                    except:
                        # Ignore selector-specific errors and try the next one.
                        continue

                if not elements:
                    return []

                results = []
                for el in elements:
                    text = await el.inner_text()
                    if not text:
                        continue

                    # Extract the first dollar amount in the text.
                    match = re.search(r"\$(\d+)", text)
                    if match:
                        price = int(match.group(1))
                        results.append({
                            "price": price,
                            "carrier": "Unknown",
                            "origin": "Unknown",
                            "destination": "Unknown",
                            "link": url
                        })

                return results

            except Exception:
                # On any failure, return an empty list rather than raising.
                return []

            finally:
                await browser.close()


    def _build_url(self, origin: str, destination: str | None) -> str:
        # Construct a Google Flights query URL for either a specific
        # destination or an "everywhere" search.
        if destination:
            return f"https://www.google.com/travel/flights?q=flights%20from%20{origin}%20to%20{destination}"
        else:
            return f"https://www.google.com/travel/flights?q=flights%20from%20{origin}%20to%20everywhere"

    def search(
        self,
        origin: str,
        destination: str | None,
        max_price: int | None,
        limit: int = 5,
    ) -> List[Dict[str, Any]]:

        # Build the query URL and perform the async scraping.
        url = self._build_url(origin, destination)
        results = asyncio.run(self._fetch_price(url))

        # Apply a client-side max price filter if requested.
        if max_price is not None:
            results = [r for r in results if r["price"] <= max_price]

        # Return up to `limit` results to mimic API behavior.
        return results[:limit]