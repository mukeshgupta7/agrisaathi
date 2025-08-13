from __future__ import annotations

import os
from typing import Dict, List

import requests


class MandiAPI:
    def __init__(self) -> None:
        self.api_key = os.getenv("AGMARKNET_API_KEY", "")

    def fetch_prices_from_query(self, query: str) -> List[Dict]:
        if not self.api_key:
            return []

        # Placeholder simple fetch using data.gov.in agmarknet dataset structure
        # In practice, parse commodity/state/market from query and build params
        try:
            url = (
                "https://api.data.gov.in/resource/9ef84268-d588-465a-a308-a864a43d0070"
            )
            params = {
                "api-key": self.api_key,
                "format": "json",
                "limit": 10,
            }
            res = requests.get(url, params=params, timeout=12)
            if res.status_code != 200:
                return []
            records = res.json().get("records", [])
            mapped = []
            for r in records:
                mapped.append(
                    {
                        "commodity": r.get("commodity"),
                        "variety": r.get("variety"),
                        "market": r.get("market"),
                        "state": r.get("state"),
                        "modal_price": r.get("modal_price"),
                        "min_price": r.get("min_price"),
                        "max_price": r.get("max_price"),
                        "arrival_date": r.get("arrival_date"),
                    }
                )
            return mapped
        except Exception:
            return []


def get_mandi_prices(crop: str, state: str) -> str:
    """
    Convenience wrapper expected by agents. Returns a compact string of prices
    or an offline message when API is not configured.
    """
    api = MandiAPI()
    records = api.fetch_prices_from_query(f"{crop} {state}")
    if not records:
        return f"Offline mandi prices for {crop} in {state} not available."
    top = records[:5]
    joined = "; ".join(
        f"{r.get('market')}: ₹{r.get('modal_price')}" for r in top if r.get('market') and r.get('modal_price')
    )
    return joined or f"No prices found for {crop} in {state}."

