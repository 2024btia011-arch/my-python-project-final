## War-Time Crisis Support API

This repository contains a **FastAPI** application designed to provide critical decision support and information management during humanitarian crises. The system integrates automated risk assessment for refugee routing, misinformation detection, and panic level monitoring to assist relief teams and affected individuals.

---

Key Features

* **Refugee Route Planner**: A dynamic routing engine that calculates safe paths from origins (like "Oil Refinery") to relief stations. It provides risk scores, estimated travel times, and interactive Mapbox-powered visualization.
* **Truth Shield (Misinformation Filter)**: An endpoint that analyzes statements for "red flag" keywords and absolute claims to provide a credibility score and verdict (e.g., "Likely Misinformation").
* **Panic Meter**: A sentiment analysis tool designed to detect high-stress triggers in messages, categorizing the severity of the situation from "Low" to "Critical."
* **Interrogate DSS**: A Decision Support System (DSS) knowledge base that provides real-time data on food distribution, water access, medical facilities, and shelter capacity.

---

Technical Stack

* [cite_start]**Backend**: Python, FastAPI [cite: 1]
* [cite_start]**Web Server**: Uvicorn [cite: 1]
* **Data Validation**: Pydantic
* **Frontend**: HTML5, CSS3, JavaScript
* **Mapping**: Mapbox GL JS

---

Prerequisites

Before running the application, ensure you have:
1.  **Python 3.8+** installed.
2.  A **Mapbox Access Token** (replace `YOUR_MAPBOX_TOKEN` in `main.py` to enable the map).

---

Installation & Setup

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/your-username/your-repo-name.git
    cd your-repo-name
    ```

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the application**:
    ```bash
    uvicorn main:app --reload
    ```

4.  **Access the interface**:
    * **Interactive Map/UI**: Open `http://127.0.0.1:8000/` in your browser.
    * **API Documentation (Swagger UI)**: Open `http://127.0.0.1:8000/docs`.

---

API Endpoints Summary

| Endpoint | Method | Description |
| :--- | :--- | :--- |
| `/refugee-route` | `GET` | Generates a safe route with coordinates and risk level. |
| `/truth-shield` | `POST` | Analyzes a statement for credibility and misinformation. |
| `/panic-meter` | `POST` | Evaluates the urgency/panic level of a report or message. |
| `/interrogate-dss` | `POST` | Queries the humanitarian operations database for specific resources. |

---

 Disclaimer
This is a decision-support tool. In actual crisis scenarios, always prioritize official instructions from local authorities and recognized international humanitarian organizations (e.g., Red Cross, UN).

---
