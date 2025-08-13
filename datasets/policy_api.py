from __future__ import annotations

from typing import Dict, List


class PolicyAPI:
    def fetch_policies_from_query(self, query: str) -> List[Dict]:
        # Placeholder: integrate with official portals or datasets
        return []


def get_policy_info(policy_name: str) -> str:
    """
    Convenience wrapper expected by agents. Returns an offline message until
    integrated with real policy sources.
    """
    return f"Policy info for {policy_name} is offline. Upload policy.csv for local results."

