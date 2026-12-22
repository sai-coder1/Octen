# ResearchMate — Research & Intelligence Assistant

A lightweight research assistant that helps users discover web information and explore curated technology news briefings through a responsive dashboard.

ResearchMate combines **FastAPI, the Octen Search SDK, and a custom thread-safe LRU cache** to retrieve and organize web search results while reducing repeated external API requests.

**Live Demo:** [ResearchMate Dashboard](https://octen-frontend.vercel.app/)

**Repository:** [GitHub – sai-coder1/Octen](https://github.com/sai-coder1/Octen)

---

## Overview

Finding relevant information across multiple websites can involve repetitive searches and unnecessary navigation.

ResearchMate provides a centralized interface for searching topics, exploring article sources, and viewing curated technology briefings.

The backend uses an in-memory caching system to reuse previously retrieved search results when identical queries are requested again.

The project focuses on:

- Backend API development using FastAPI.
- External search API integration.
- Custom LRU cache implementation using a dictionary and doubly linked list.
- TTL-based cache expiration.
- Thread-safe cache operations.
- API validation, error handling, and logging.
- A responsive frontend built with vanilla JavaScript.

## Features

### 1. Web Search

- Search for topics using the Octen Search SDK.
- Retrieve article titles, source URLs, highlights, and available images.
- Configure the number of results returned.
- Clean retrieved article highlights to remove duplicate headlines and unnecessary metadata.

### 2. Daily Intelligence Briefing

Provides curated search results across four default categories:

- AI & Research
- Global Tech
- Developer News
- Jobs & Internships

Also supports personalized briefings using four unique topics selected from 12 predefined research topics.

### 3. Custom LRU Cache

Implemented an in-memory Least Recently Used (LRU) cache using:

- Python dictionary for average O(1) key lookup.
- Doubly linked list for O(1) insertion, removal, and recency updates.
- Head and tail sentinel nodes for simplified list operations.
- `threading.Lock` for synchronization of cache operations.

**Cache configuration:**

| Property | Value |
|---|---|
| Default capacity | 100 entries |
| Default TTL | 600 seconds |
| Eviction policy | Least Recently Used |
| Storage | In-memory |
| Synchronization | Threading Lock |

### 4. TTL-Based Expiration

Cached entries have an expiration time.

When an entry is accessed, its expiration is checked. Expired entries are removed and treated as cache misses.

Updating an existing entry refreshes its expiration time and moves it to the most recently used position.

### 5. Cache Statistics

The `/stats` endpoint exposes cache-related metrics:

- Cache hits
- Cache misses
- Evictions
- Cache hit rate
- External API search attempts

These metrics help observe cache behaviour and external API usage.

### 6. Error Handling and Validation

- Pydantic-based request and response validation.
- Search query and result-count constraints.
- Handling of external API rate limits.
- Authentication and connection error handling.
- Timeout handling.
- Application logging for debugging and monitoring.

### 7. Responsive Frontend

- Built using HTML5, CSS3, and vanilla JavaScript.
- Responsive desktop, tablet, and mobile layouts.
- Dynamic article rendering.
- Loading skeletons.
- Article thumbnails and publisher favicons where available.

---

## System Architecture

```text
                 USER
                   |
                   v
       FRONTEND (HTML / CSS / JS)
                   |
              HTTP Requests
                   |
                   v
          FASTAPI BACKEND
                   |
          +--------+--------+
          |        |        |
          v        v        v
        Search   Briefing  Stats
        Router   Router    Router
          |        |
          v        v
       SEARCH SERVICE
          |
          v
     NORMALIZE QUERY
          |
          v
       LRU CACHE
          |
       +--+--+
       |     |
      HIT   MISS
       |     |
       v     v
    Return  Octen Search
    Cached     SDK
    Result      |
                v
          PROCESS RESULTS
                |
                v
          STORE IN CACHE
                |
                v
          RETURN RESULTS
```

### Backend Responsibilities

| Component | Responsibility |
|---|---|
| API routes | Handle HTTP requests and responses |
| Search service | Coordinate search operations and caching |
| News service | Manage default and custom briefing topics |
| LRU cache | Store and retrieve cached results |
| Pydantic schemas | Validate structured search responses |
| Core configuration | Load environment variables |
| Logging configuration | Configure application logging |

---

## Technology Stack

### Backend

- Python 3.10+
- FastAPI
- Uvicorn
- Pydantic
- Octen Python SDK
- Python threading and time modules
- python-dotenv
- pytest
- HTTPX

### Frontend

- HTML5
- CSS3
- Vanilla JavaScript (ES6+)
- Fetch API

---

## Project Structure

```text
Octen/
│
├── backend/
│   ├── api/
│   │   └── routes/
│   │       ├── search.py
│   │       ├── briefing.py
│   │       └── stats.py
│   │
│   ├── cache/
│   │   ├── lru_cache.py
│   │   ├── test_thread_safety.py
│   │   └── test_ttl.py
│   │
│   ├── core/
│   │   └── config.py
│   │
│   ├── schemas/
│   │   └── search.py
│   │
│   ├── services/
│   │   ├── search_service.py
│   │   └── news_service.py
│   │
│   ├── logging_config.py
│   └── main.py
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── app.js
│
├── tests/
│   └── test_search.py
│
├── .env.example
├── .gitignore
├── requirements.txt
├── serve_frontend.py
├── test_news.py
├── test_octen.py
└── README.md
```

---

## Installation and Setup

### Prerequisites

- Python 3.10 or higher
- Git
- An Octen API key

### 1. Clone the repository

```bash
git clone https://github.com/sai-coder1/Octen.git

cd Octen
```

### 2. Create a virtual environment

**Windows PowerShell:**

```powershell
python -m venv .venv

.\.venv\Scripts\Activate.ps1
```

**macOS/Linux:**

```bash
python3 -m venv .venv

source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file using the example:

**Windows:**

```powershell
Copy-Item .env.example .env
```

**macOS/Linux:**

```bash
cp .env.example .env
```

Add your Octen API key:

```env
OCTEN_API_KEY=your_octen_api_key
```

Keep your API key private. Never commit your `.env` file.

---

## Running the Application

### 1. Start the backend

From the project root:

```bash
python -m uvicorn backend.main:app --reload --port 8000
```

Backend:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

### 2. Start the frontend

Open another terminal from the project root:

```bash
python -m http.server 5500 --directory frontend
```

Open:

`http://127.0.0.1:5500`

---

## API Reference

### 1. Search API

**Endpoint:** `GET /search`

Retrieves web search results for a given query.

**Parameters:**

| Parameter | Type | Default | Constraints |
|---|---|---|---|
| q | String | Required | Minimum 1 character |
| count | Integer | 3 | 1–10 |

**Example:**

```http
GET /search?q=Python&count=5
```

**Example response:**

```json
{
  "query": "Python",
  "count": 1,
  "results": [
    {
      "title": "Python Documentation",
      "url": "https://example.com",
      "highlight": "Information about Python...",
      "favicon": null,
      "image_url": null
    }
  ]
}
```

### 2. Daily Briefing API

**Endpoint:** `GET /daily-briefing`

Retrieves curated articles across four default categories.

Custom topics can be provided using the `topics` query parameter. Exactly four unique topics must be selected from the approved topic list.

**Example:**

```http
GET /daily-briefing
```

**Example response:**

```json
{
  "categories": {
    "AI & Research": [],
    "Global Tech": [],
    "Developer News": [],
    "Jobs & Internships": []
  },
  "total_articles": 0
}
```

### 3. Statistics API

**Endpoint:** `GET /stats`

Returns cache statistics and external API search attempts.

**Example response:**

```json
{
  "cache": {
    "hits": 14,
    "misses": 5,
    "evictions": 0,
    "hit_rate": 73.68
  },
  "api_attempts": 5
}
```

The statistics represent the current application process and are not persistent across restarts.

---

## Testing

The project includes tests for API behaviour, input validation, caching, and external API error handling.

Run the test suite:

```bash
python -m pytest
```

Run with verbose output:

```bash
python -m pytest -v
```

Run individual cache verification scripts:

```bash
python -m backend.cache.test_ttl

python -m backend.cache.test_thread_safety
```

---

## Current Limitations

- **In-memory caching:** Cache data is lost when the backend process restarts.
- **Multiple workers:** Each worker process maintains its own independent cache.
- **Cache observability:** Current statistics focus on cache hits, misses, evictions, hit rate, and API search attempts. Detailed latency and throughput measurements are not yet exposed.
- **External dependency:** Search functionality depends on the availability and rate limits of the Octen service.
- **Thumbnail availability:** Article images depend on the metadata returned by the upstream search provider.
- **Deployment configuration:** CORS origins are currently configured for the development frontend and deployed Vercel frontend.

## Future Improvements

- Add response-time metrics and reproducible cache benchmarks.
- Expand LRU cache edge-case testing.
- Add automated CI testing using GitHub Actions.
- Improve cache statistics synchronization.
- Introduce Redis for shared caching across multiple workers.
- Add persistent saved research collections.
- Support exporting research results to Markdown.
- Add configurable research topic subscriptions.

---

## Author

**Sai Tejaswini**

B.Tech Computer Science and Engineering

[GitHub](https://github.com/sai-coder1)

[LinkedIn](https://www.linkedin.com/in/bhumireddy-saitejaswini/)

---

ResearchMate is an ongoing project focused on backend development, data structures, caching strategies, API integration, and practical software engineering.
