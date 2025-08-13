from app import get_uploaded_data

class CropAgent:
    async def handle(self, intent, entities, location):
        loc = location or entities.get("location", "Barabanki")
        crop = entities.get("crop", "").lower()

        df = get_uploaded_data("crop")
        if df is not None:
            if 'location' in df.columns and 'recommended_variety' in df.columns:
                filtered = df[df['location'].astype(str).str.lower() == str(loc).lower()]
            else:
                filtered = df.iloc[0:0]
            if not filtered.empty:
                recs = "; ".join(filtered['recommended_variety'].astype(str))
                return {
                    "answer": f"(From CSV) Recommended crop/varieties for {loc}: {recs}",
                    "explanation": "Using user-uploaded crop recommendation CSV.",
                    "sources": ["CSV upload"]
                }

        # Fallback: static/advisory example
        return {
            "answer": "Recommended seed variety for rabi wheat is PBW 343 (general advisory).",
            "explanation": "Fallback advisory data.",
            "sources": ["General agricultural advisories"]
        }
