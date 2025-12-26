ReviewPulse AI

Agentic Review Trend Analysis System

Overview

ReviewPulse AI is an end-to-end, agentic AI system that ingests Google Play Store reviews as daily batches, automatically discovers, consolidates, and tracks evolving topics, and generates a rolling 30-day trend analysis for product issues, feature requests, and user feedback.

The system is designed to address the key challenge highlighted in the assignment:

Preventing near-duplicate topics from fragmenting trend analysis.

Key Features

Daily Batch Ingestion
Reviews are processed once per day to preserve time-series integrity.

Agentic Topic Discovery & Consolidation

Topics are discovered dynamically using semantic clustering

A dedicated topic resolution agent compares newly discovered topics with existing canonical topics and decides whether to merge or create new categories

Prevents cases like:

“Delivery guy was rude”

“Delivery partner behaved badly”

“Delivery person was impolite”
➜ All merged into Delivery Partner Rude

Rolling Trend Analysis (T-30 → T)
Generates a 30-day rolling window where:

Rows = Topics

Columns = Dates

Cells = Frequency of topic occurrence

Interactive Dashboard
Lightweight, user-friendly UI served directly via FastAPI for easy exploration.

One-Folder, One-Command Execution
No external services required.

Architecture
Google Play Store Reviews
        ↓ (Daily Batch)
Review Ingestion
        ↓
Text Preprocessing
        ↓
Topic AI Engine (Clustering)
        ↓
Agentic Topic Resolution (Merge / Create)
        ↓
Trend Engine (T-30 → T)
        ↓
FastAPI Backend
        ↓
Interactive Dashboard

Technology Stack
Component	Technology
Language	Python 3
Backend	FastAPI
NLP	TF-IDF + KMeans
Agentic Logic	Semantic similarity + memory
Storage	JSON (append-only)
UI	HTML + CSS + JavaScript
Visualization	Dynamic table

Note: Traditional topic modeling approaches such as LDA or TopicBERT are intentionally not used, in accordance with assignment constraints.

Folder Structure (Single Folder)
reviewpulse/
│
├── app.py
├── utils.py
├── requirements.txt
├── data.json
└── templates/
    └── dashboard.html

How the Agentic AI Works

Reviews are clustered to generate candidate topics

Each candidate topic is passed to a topic resolution agent

The agent:

Compares semantic similarity with existing canonical topics

Merges if similarity exceeds a threshold

Otherwise creates a new topic

Canonical topics are persisted and reused across future batches

This ensures:

High recall

No topic fragmentation

Accurate long-term trends

Setup Instructions
1. Install Dependencies
pip install -r requirements.txt

2. Initialize Data Store

Ensure data.json contains:

[]

3. Run the Application
uvicorn app:app --reload

4. Open Dashboard
http://127.0.0.1:8000

How to Use

Click “Ingest Today’s Reviews”

The system:

Processes the daily batch

Updates canonical topics

Rebuilds the rolling trend table

Refresh or revisit the dashboard to see updated trends

Repeated daily ingestion automatically builds a T-30 → T trend matrix.

Output Format

The generated report strictly follows assignment requirements:

Topic	Day-1	Day-2	…	Day-T
Delivery Issue	12	8	…	23
Food Stale	5	7	…	11
Delivery Partner Rude	8	12	…	9
Assumptions

Reviews are treated as immutable daily batches

Topic definitions are allowed to evolve over time

Current implementation uses mock data; Google Play scraping can be plugged in without architectural changes

Extensibility

The system is designed to easily support:

Real Google Play Store scraping

Sentiment analysis per topic

Spike / anomaly detection

Exportable CSV or dashboard integrations

Submission Notes

This project satisfies all assignment constraints:

✅ Agentic AI approach

✅ Near-duplicate topic consolidation

✅ No LDA / TopicBERT

✅ Rolling trend analysis

✅ Clean, explainable architecture

Author

Shashwat Mishra
Senior AI Engineer Assignment – Pulsegen Technologies

If you want, next I can:

🎥 Write your 2-minute video demo script

📦 Give a final submission checklist

🧪 Review your repo like an interviewer

Just say the word.

give for git read me

Perfect 👍
Below is a clean, concise, GitHub-style README.md that recruiters and reviewers expect.
It’s shorter than the earlier one, scannable, and 100% aligned with the Pulsegen assignment.

You can copy-paste this directly into README.md in your repo.

ReviewPulse AI 🚀

Agentic Review Trend Analysis System

📌 Problem Statement

Build an AI agent that consumes daily Google Play Store reviews (treated as batches) and generates a rolling 30-day trend analysis of issues, requests, and feedback, while avoiding duplicate or fragmented topics.

✅ Solution Overview

ReviewPulse AI is a single-folder, end-to-end agentic AI system that:

Ingests reviews daily

Discovers topics automatically

Merges semantically similar topics using an AI agent

Produces a T-30 → T trend table

Displays results in an interactive dashboard

🧠 Key Highlights

Agentic Topic Resolution

Dynamically decides whether to merge or create topics

Prevents fragmentation like:

“Delivery guy was rude”

“Delivery partner behaved badly”

“Delivery person was impolite”
→ Merged into one canonical topic

No LDA / TopicBERT

Uses semantic clustering + agent reasoning (as required)

Rolling Trend Analysis

Rows → Topics

Columns → Dates (T-30 → T)

Cells → Frequency

One Folder, One Command

Easy to run and review

🏗️ Architecture
Daily Reviews
   ↓
Text Preprocessing
   ↓
Topic Discovery (Clustering)
   ↓
Agentic Topic Consolidation
   ↓
Trend Engine (T-30 → T)
   ↓
FastAPI + Interactive Dashboard

🛠️ Tech Stack

Language: Python 3

Backend: FastAPI

NLP: TF-IDF + KMeans

Agent Logic: Semantic similarity (cosine)

Storage: JSON

UI: HTML, CSS, JavaScript

📁 Project Structure (Single Folder)
reviewpulse/
├── app.py
├── utils.py
├── requirements.txt
├── data.json
└── templates/
    └── dashboard.html

▶️ How to Run
1. Install dependencies
pip install -r requirements.txt

2. Initialize data store
[]

3. Start the app
uvicorn app:app --reload

4. Open in browser
http://127.0.0.1:8000

📊 Output Format
Topic	Day-1	Day-2	…	Day-T
Delivery Issue	12	8	…	23
Food Stale	5	7	…	11
Delivery Partner Rude	8	12	…	9
🎯 Assignment Compliance
Requirement	Status
Agentic AI approach	✅
Topic deduplication	✅
No LDA / TopicBERT	✅
Daily batch processing	✅
T-30 trend table	✅
Interactive output	✅
🔮 Future Enhancements

Google Play Store scraping

Sentiment analysis per topic

Spike / anomaly detection

Exportable CSV reports

👤 Author

Shashwat Mishra
