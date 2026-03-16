
"""
Deal engine that uses a FlightProvider to find curated and wildcard deals.

This module coordinates searching for flights for explicit curated
destinations (with a target price) as well as wildcard/open-destination
searches (find cheap anywhere tickets).
"""

from typing import List, Dict, Any
from destinations import Destination, WildcardRules
from providers import FlightProvider
from rich.progress import Progress


class DealEngine:
    """
    Engine that queries a `FlightProvider` for deals.

    The engine exposes two convenience methods:
    - `find_curated_deals`: checks a list of named destinations with target prices.
    - `find_wildcard_deals`: searches for cheap fares to anywhere within rules.
    """

    def __init__(self, provider: FlightProvider):
        # Provider implements the actual flight search logic (API, scraping, mock)
        self.provider = provider

    def find_curated_deals(
        self,
        home_airport: str,
        destinations: List[Destination],
    ) -> List[Dict[str, Any]]:
        """
        Search curated destinations for fares below each destination's target price.

        Returns a list of deal dictionaries containing metadata used by the
        caller for display or persistence.
        """

        deals: List[Dict[str, Any]] = []

        # Show a progress bar while checking each curated destination.
        with Progress() as progress:
            task = progress.add_task(
                f"[cyan]Checking curated destinations from {home_airport}...",
                total=len(destinations)
            )

            for dest in destinations:
                # Delegate actual flight lookup to the provider implementation.
                flights = self.provider.search(
                    origin=home_airport,
                    destination=dest.airport,
                    max_price=dest.target_price,
                    limit=3,
                )

                # Convert provider flight records into a normalized deal shape.
                for f in flights:
                    deals.append(
                        {
                            "type": "curated",
                            "city": dest.city,
                            "airport": dest.airport,
                            "target_price": dest.target_price,
                            "found_price": f["price"],
                            "carrier": f["carrier"],
                            "link": f["link"],
                        }
                    )

                progress.update(task, advance=1)

        return deals

    def find_wildcard_deals(
        self,
        home_airport: str,
        wildcard: WildcardRules,
    ) -> List[Dict[str, Any]]:
        # If wildcard searching is disabled in config, skip it.
        if not wildcard.enabled:
            return []

        # Single-task progress indicator for the wildcard search.
        with Progress() as progress:
            task = progress.add_task(
                f"[magenta]Searching wildcard deals from {home_airport}...",
                total=1
            )

            # Request open-destination results from the provider by passing
            # `destination=None` which most providers interpret as "anywhere".
            flights = self.provider.search(
                origin=home_airport,
                destination=None,
                max_price=wildcard.max_price,
                limit=wildcard.max_results,
            )

            progress.update(task, advance=1)

        # Normalize provider results to a consistent wildcard deal shape.
        return [
            {
                "type": "wildcard",
                "origin": home_airport,
                "found_price": f["price"],
                "carrier": f["carrier"],
                "link": f["link"],
                "destination": f.get("destination"),
            }
            for f in flights
        ]

