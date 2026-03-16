
"""
Lightweight wrapper around the Kiwi Tequila flight search API.

The `FlightAPI` class encapsulates HTTP details and exposes
`search_flights` which returns a dict with `success` and either
`data` (on success) or `error` (on failure).
"""

import requests
from typing import Optional, Dict, Any


class FlightAPI:
    """
    Wrapper for the Kiwi Tequila API (free tier).
    """

    def __init__(self, api_key: str):
        self.api_key = api_key
        self.endpoint = "https://api.tequila.kiwi.com/v2/search"
        self.headers = {"apikey": self.api_key}

    def search_flights(
        self,
        origin: str,
        destination: Optional[str] = None,
        max_price: Optional[int] = None,
        limit: int = 5
    ) -> Dict[str, Any]:
        """
        Search for flights from origin to destination (or anywhere if destination is None).
        """
        # Build query parameters expected by the Tequila API.
        params = {
            "fly_from": origin,
            "limit": limit,
            "curr": "USD",
            "sort": "price"
        }

        if destination:
            params["fly_to"] = destination

        if max_price:
            params["price_to"] = max_price

        try:
            # Perform the HTTP request with headers set in the constructor.
            response = requests.get(self.endpoint, headers=self.headers, params=params)
            response.raise_for_status()
            # On success return a dict containing the parsed JSON payload.
            return {"success": True, "data": response.json()}
        except requests.exceptions.RequestException as e:
            # Bubble up a simple error structure the caller can inspect.
            return {"success": False, "error": str(e)}
