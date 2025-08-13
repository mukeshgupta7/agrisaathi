from datasets.finance_api import get_finance_info
from app import get_uploaded_data

class FinanceAgent:
    async def handle(self, intent, entities, location):
        loan_type = entities.get("loan_type", "crop loan").lower()

        df = get_uploaded_data("finance")
        if df is not None:
            if 'loan_type' in df.columns:
                filtered = df[df['loan_type'].astype(str).str.lower() == loan_type]
            else:
                filtered = df.iloc[0:0]
            if not filtered.empty:
                recs = "; ".join(f"{row['scheme_name']}: {row['description']}" for _, row in filtered.iterrows())
                return {
                    "answer": f"(From CSV) {recs}",
                    "explanation": "Using user-uploaded finance schemes CSV.",
                    "sources": ["CSV upload"]
                }

        info = get_finance_info()
        return {
            "answer": info,
            "explanation": "Fetched from data.gov.in finance schemes dataset.",
            "sources": ["data.gov.in"]
        }
