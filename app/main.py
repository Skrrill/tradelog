from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def home():
	return {"app": "TradeLog", "status": "running"}

@app.get("/health")
def health():
	return {"ok": True}