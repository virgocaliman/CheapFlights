
"""
Destination definitions and loader for configuration stored in `config.yaml`.

This module defines simple data classes for curated destinations and
wildcard search rules along with a loader that parses the YAML config.
"""

import yaml
from dataclasses import dataclass
from typing import List, Dict, Any


@dataclass
class Destination:
    city: str
    airport: str
    target_price: int


@dataclass
class WildcardRules:
    enabled: bool
    max_price: int
    max_results: int


class DestinationLoader:
    def __init__(self, config_path: str = "config.yaml"):
        self.config_path = config_path

    def load(self) -> Dict[str, Any]:
        # Read YAML config file from disk.
        with open(self.config_path, "r") as f:
            config = yaml.safe_load(f)

        # The config should provide a list of home airports (e.g. ["JFK"]).
        home_airports = config.get("home_airports", [])
        if not home_airports:
            raise ValueError("Missing 'home_airports' in config.yaml")

        # Build Destination objects from the YAML entries.
        destinations = [
            Destination(
                city=item["city"],
                airport=item["airport"],
                target_price=item["target_price"]
            )
            for item in config.get("destinations", [])
        ]

        # Load wildcard/open-destination search rules with safe defaults.
        wildcard_cfg = config.get("wildcard_rules", {})
        wildcard = WildcardRules(
            enabled=wildcard_cfg.get("enabled", False),
            max_price=wildcard_cfg.get("max_price", 200),
            max_results=wildcard_cfg.get("max_results", 5)
        )

        # Return a simple dict containing the parsed configuration.
        return {
            "home_airports": home_airports,
            "destinations": destinations,
            "wildcard": wildcard
        }
