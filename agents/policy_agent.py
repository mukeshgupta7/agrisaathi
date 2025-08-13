from datasets.policy_api import get_policy_info
from app import get_uploaded_data

class PolicyAgent:
    async def handle(self, intent, entities, location):
        policy_name = entities.get("policy", "PM-Kisan")

        df = get_uploaded_data("policy")
        if df is not None:
            if 'policy_name' in df.columns:
                filtered = df[df['policy_name'].astype(str).str.lower() == policy_name.lower()]
            else:
                filtered = df.iloc[0:0]
            if not filtered.empty:
                info = "; ".join(filtered['details'])
                return {
                    "answer": f"(From CSV) {info}",
                    "explanation": "Using user-uploaded policy CSV.",
                    "sources": ["CSV upload"]
                }

        info = get_policy_info(policy_name)
        return {
            "answer": info,
            "explanation": "Fetched from government portal.",
            "sources": ["PM-Kisan / official policy site"]
        }
