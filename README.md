# 🚀 Event Analytics Backend (FastAPI + Celery)

## 📌 Overview

This project is a backend system for ingesting, processing, and analyzing events in a scalable way.

It supports:

* Secure authentication (JWT)
* API key-based event ingestion
* Asynchronous processing using Celery & Redis
* Real-time analytics dashboard

---

## 🛠️ Tech Stack

* **Backend Framework:** FastAPI
* **Database:** PostgreSQL / SQLite
* **ORM:** SQLAlchemy
* **Authentication:** JWT (OAuth2)
* **Async Processing:** Celery
* **Message Broker:** Redis

---

## 🔐 Features

### ✅ Authentication

* User Signup & Login
* JWT-based authentication
* Protected APIs

### 🔑 API Key System

* Generate API keys per organization
* Secure event ingestion using API keys

### 📥 Event Ingestion

* Events are sent via API
* Processed asynchronously using Celery

### 📊 Dashboard Analytics

* Total events count
* Events grouped by date
* Event type breakdown
* Date range filtering

---

## ⚡ Architecture

Client → FastAPI → Celery → Redis → Worker → Database

* API receives event
* Sends to Celery queue
* Worker processes and stores event
* Dashboard APIs aggregate data

---

## 🚀 Setup Instructions

### 1️⃣ Clone Repository

```bash
git clone git@github.com:shivangirajput123/python-project.git
cd python-project
```

---

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 3️⃣ Start FastAPI Server

```bash
uvicorn app.main:app --reload
```

---

### 4️⃣ Start Redis

```bash
redis-server
```

---

### 5️⃣ Start Celery Worker

```bash
celery -A worker.celery_worker.celery_app worker --loglevel=info
```

---

## 🔑 API Usage

### Signup

```
POST /auth/signup
```

### Login

```
POST /auth/login
```

### Generate API Key

```
POST /api-key/
```

### Send Event

```
POST /events
Header: x-api-key: YOUR_API_KEY
```

### Dashboard

```
GET /dashboard/
```

---

## 📊 Example Dashboard Response

```json
{
  "total_events": 10,
  "events_per_day": [
    {"date": "2026-05-12", "count": 5}
  ],
  "event_types": [
    {"event_name": "login", "count": 6},
    {"event_name": "signup", "count": 4}
  ]
}
```

---

## 💡 Key Highlights

* Scalable event ingestion using async processing
* Multi-tenant support via organization-based isolation
* Clean architecture (routers, services, models separation)
* Production-ready backend design

---

## 👨‍💻 Author

**Shivangi Rajput**

---
