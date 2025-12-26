import re, json
from datetime import timedelta
from pathlib import Path
import pandas as pd
import numpy as np

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
from sklearn.metrics.pairwise import cosine_similarity

import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# ---------- NLTK SAFE INIT ----------
try:
    stop_words = set(stopwords.words("english"))
except LookupError:
    nltk.download("stopwords")
    stop_words = set(stopwords.words("english"))

try:
    lemmatizer = WordNetLemmatizer()
except LookupError:
    nltk.download("wordnet")
    lemmatizer = WordNetLemmatizer()

# ---------- STORAGE ----------
DB = Path("data.json")

def load_data():
    if not DB.exists():
        return []
    try:
        with open(DB, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []

def save_records(records):
    data = load_data()
    data.extend(records)
    with open(DB, "w") as f:
        json.dump(data, f, indent=2)

# ---------- PREPROCESS ----------
def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z ]", "", text)
    words = text.split()
    words = [lemmatizer.lemmatize(w) for w in words if w not in stop_words]
    return " ".join(words)

# ---------- AGENT MEMORY ----------
CANONICAL_TOPICS = []

def topic_similarity(t1, t2, vectorizer):
    vecs = vectorizer.transform([t1, t2])
    return cosine_similarity(vecs[0], vecs[1])[0][0]

def resolve_topic(new_topic, vectorizer, threshold=0.75):
    for existing in CANONICAL_TOPICS:
        sim = topic_similarity(new_topic, existing, vectorizer)
        if sim >= threshold:
            return existing
    CANONICAL_TOPICS.append(new_topic)
    return new_topic

# ---------- TOPIC AI ENGINE (AGENTIC) ----------
def cluster_topics(texts, k=5):
    vectorizer = TfidfVectorizer(max_features=500)
    X = vectorizer.fit_transform(texts)

    model = KMeans(n_clusters=k, random_state=42)
    labels = model.fit_predict(X)

    feature_names = vectorizer.get_feature_names_out()
    topics = {}

    for cluster_id in range(k):
        idx = np.where(labels == cluster_id)[0]
        if len(idx) == 0:
            continue

        center = model.cluster_centers_[cluster_id]
        top_words = [feature_names[i] for i in center.argsort()[-3:]]
        raw_topic = " ".join(top_words).title()

        canonical = resolve_topic(raw_topic, vectorizer)
        topics.setdefault(canonical, []).extend([texts[i] for i in idx])

    return topics

# ---------- TREND ENGINE (T-30 → T) ----------
def trend_last_30_days():
    data = load_data()
    if not data:
        return {}

    df = pd.DataFrame(data)
    df["date"] = pd.to_datetime(df["date"])

    last_day = df["date"].max()
    start = last_day - timedelta(days=30)

    df = df[df["date"] >= start]

    pivot = df.pivot_table(
        index="topic",
        columns="date",
        values="count",
        fill_value=0
    )

    pivot.columns = pivot.columns.strftime("%b %d")
    return pivot.to_dict()
