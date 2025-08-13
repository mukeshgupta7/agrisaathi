from __future__ import annotations

from typing import Dict, List


class FinanceAPI:
    def fetch_schemes_from_query(self, query: str) -> List[Dict]:
        # Placeholder: integrate with NABARD or data.gov.in datasets
        return []


def get_finance_info() -> str:
    """
    Convenience wrapper expected by agents. Returns a simple offline message
    until integrated with real data sources.
    """
    return "Finance data service offline. Upload finance.csv for local results."

