from fastapi import FastAPI, Request, File, UploadFile, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import pandas as pd
import io
import json
from pathlib import Path
import os


app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Store uploaded data in memory for quick use
UPLOADED_DATA = {}


def get_uploaded_data(data_type):
	return UPLOADED_DATA.get(data_type)


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
	return templates.TemplateResponse("index.html", {"request": request})


@app.post("/upload")
async def upload_csv(file: UploadFile = File(...), data_type: str = Form(...)):
	"""
	Upload a CSV file and register it for use by agents.
	data_type = 'market', 'soil', 'custom', etc.
	"""
	try:
		contents = await file.read()
		df = pd.read_csv(io.BytesIO(contents))
		UPLOADED_DATA[data_type] = df
		return {"status": "success", "rows": len(df), "columns": list(df.columns)}
	except Exception as e:
		return {"status": "error", "message": str(e)}


@app.on_event("startup")
async def preload_sample_csvs():
	"""
	Load sample CSVs into memory so the app works out-of-the-box.
	"""
	samples = {
		"weather": "sample_csv/weather.csv",
		"market": "sample_csv/mandi_prices.csv",
		"finance": "sample_csv/finance.csv",
		"policy": "sample_csv/policy.csv",
		"crop": "sample_csv/crop.csv",
	}
	for key, rel_path in samples.items():
		path = Path(rel_path)
		if path.exists():
			try:
				UPLOADED_DATA[key] = pd.read_csv(path)
			except Exception:
				pass


@app.get("/ask")
async def ask(query: str, lang: str = "en"):
	try:
		# Lazy imports to avoid circular dependencies with agents importing from app
		from nlp.translator import translate_to_en, translate_to_local
		from nlp.intent_detector import detect_intent
		from agents.orchestrator import MultiAgentOrchestrator

		original_query = query
		query_en = translate_to_en(query) if lang != "en" else query

		intent, entities = detect_intent(query_en)
		location = entities.get("location")
		orchestrator = MultiAgentOrchestrator()
		result = await orchestrator.handle_query(intent, entities, location)

		answer_en = result.get("answer", "")
		answer_out = translate_to_local(answer_en, target_lang=lang) if lang != "en" else answer_en

		return {
			"query": original_query,
			"intent": intent,
			"entities": entities,
			"answer": answer_out,
			"explanation": result.get("explanation", ""),
			"sources": result.get("sources", []),
		}
	except Exception as e:
		try:
			fallbacks = json.loads(Path("cache/offline_fallback.json").read_text(encoding="utf-8"))
		except Exception:
			fallbacks = {"generic": "Service is offline."}
		fallback_key = intent if 'intent' in locals() else 'generic'
		return {"error": str(e), "fallback": fallbacks.get(fallback_key, fallbacks.get("generic"))}
