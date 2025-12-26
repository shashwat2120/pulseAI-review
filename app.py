from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from datetime import date

from utils import (
    clean_text,
    cluster_topics,
    save_records,
    trend_last_30_days,
)

app = FastAPI(title="ReviewPulse AI")
templates = Jinja2Templates(directory="templates")

# MOCK REVIEWS (REPLACE WITH GOOGLE PLAY LATER)
def get_daily_reviews():
    return [
        "Delivery guy was rude",
        "Delivery partner behaved badly",
        "Delivery person was impolite",
        "Food was stale",
        "Food quality very bad",
        "Map not working properly",
        "Bring back 10 minute delivery",
        "App crashes during payment"
    ]

@app.get("/")
def dashboard(request: Request):
    return templates.TemplateResponse("dashboard.html", {"request": request})

@app.get("/ingest")
def ingest():
    reviews = get_daily_reviews()
    cleaned = [clean_text(r) for r in reviews]
    topics = cluster_topics(cleaned)

    today = str(date.today())
    records = []

    for topic, texts in topics.items():
        records.append({
            "date": today,
            "topic": topic,
            "count": len(texts)
        })

    save_records(records)
    return {"status": "ingested", "topics": list(topics.keys())}

@app.get("/trend")
def trend():
    return trend_last_30_days()
