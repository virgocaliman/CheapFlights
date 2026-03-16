
"""
Entry point for the Cheap Flights script.

This module loads destination and wildcard rules from `config.yaml`,
uses a `FlightProvider` implementation to search for deals, and prints
the resulting curated and wildcard deals.
"""

from destinations import DestinationLoader
# from providers import MockFlightProvider
from deal_engine import DealEngine
from google_flights_provider import GoogleFlightsProvider


def main():
    # Load destinations and wildcard rules from config.yaml
    loader = DestinationLoader()
    cfg = loader.load()

    # Choose a provider implementation. During development you can
    #   swap `MockFlightProvider` for `GoogleFlightsProvider`.
    # provider = MockFlightProvider()
    provider = GoogleFlightsProvider()
    engine = DealEngine(provider)

    # Collect curated deals for each configured home airport.
    all_curated = []
    for airport in cfg["home_airports"]:
        curated = engine.find_curated_deals(
            home_airport=airport,
            destinations=cfg["destinations"],
        )
        all_curated.extend(curated)

    # Collect wildcard (open-destination) deals for each home airport.
    all_wildcard = []
    for airport in cfg["home_airports"]:
        wildcard = engine.find_wildcard_deals(
            home_airport=airport,
            wildcard=cfg["wildcard"],
        )
        all_wildcard.extend(wildcard)

    # Print curated deals first, then wildcard results.
    print("Curated deals:")
    for d in all_curated:
        print(d)

    print("\nWildcard deals:")
    for d in all_wildcard:
        print(d)


if __name__ == "__main__":
    main()
