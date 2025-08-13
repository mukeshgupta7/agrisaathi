from datasets.mandi_api import get_mandi_prices
from app import get_uploaded_data

class MarketAgent:
    async def handle(self, intent, entities, location):
        crop = entities.get("crop", "wheat")
        state = entities.get("state", "Uttar Pradesh")

        df = get_uploaded_data("market")
        if df is not None:
            if 'commodity' in df.columns and 'state' in df.columns:
                filtered = df[
                    (df['commodity'].astype(str).str.lower() == str(crop).lower()) &
                    (df['state'].astype(str).str.lower() == str(state).lower())
                ]
            else:
                filtered = df.iloc[0:0]
            if not filtered.empty:
                prices = "; ".join(
                    f"{m}: ₹{p}/quintal" for m, p in zip(filtered['market'], filtered['modal_price'])
                )
                return {
                    "answer": f"(From CSV) {prices}",
                    "explanation": "Using user-uploaded mandi data.",
                    "sources": ["CSV upload"]
                }

        prices = get_mandi_prices(crop, state)
        return {
            "answer": prices,
            "explanation": "Fetched from Agmarknet via data.gov.in API.",
            "sources": ["data.gov.in Agmarknet"]
        }
