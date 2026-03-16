
"""
Abstract provider interface and a simple mock implementation used for
development and testing.

`FlightProvider` defines the `search` contract that concrete providers
must implement. `MockFlightProvider` returns deterministic sample data.
"""

from abc import ABC, abstractmethod
from typing import List, Dict, Any


class FlightProvider(ABC):
    @abstractmethod
    def search(
        self,
        origin: str,
        destination: str | None,
        max_price: int | None,
        limit: int = 5,
    ) -> List[Dict[str, Any]]:
        """
        Returns a list of flights.
        Each flight is a dict with at least: price, origin, destination, carrier, link.
        """
        raise NotImplementedError
    
class MockFlightProvider(FlightProvider):
    def search(
        self,
        origin: str,
        destination: str | None,
        max_price: int | None,
        limit: int = 5,
    ) -> List[Dict[str, Any]]:
        # Return a small set of deterministic mock results useful for
        # local testing without real network calls.
        flights = [
            {
                "origin": origin,
                "destination": destination or "SURPRISE",
                "price": 120,
                "carrier": "MockAir",
                "link": "https://example.com/mock-flight",
            },
            {
                "origin": origin,
                "destination": destination or "SURPRISE2",
                "price": 180,
                "carrier": "DemoJet",
                "link": "https://example.com/demo-flight",
            },
        ]

        # Apply a simple client-side max price filter if requested.
        if max_price is not None:
            flights = [f for f in flights if f["price"] <= max_price]

        return flights[:limit]