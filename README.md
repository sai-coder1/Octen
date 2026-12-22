# ResearchMate — Research & Intelligence Assistant

A lightweight research assistant for discovering web information and exploring curated technology briefings.

ResearchMate combines **FastAPI, the Octen Search SDK, and a custom thread-safe LRU cache** to retrieve and organize search results while reducing repeated external API requests.

[![Tests](https://github.com/sai-coder1/Octen/actions/workflows/tests.yml/badge.svg)](https://github.com/sai-coder1/Octen/actions/workflows/tests.yml)

**Live Demo:** [ResearchMate Dashboard](https://octen-frontend.vercel.app/)  
**Repository:** [GitHub – sai-coder1/Octen](https://github.com/sai-coder1/Octen)

---


## Dashboard Preview

![ResearchMate Dashboard](<img width="1888" height="860" alt="image" src="https://github.com/user-attachments/assets/97f2eb26-d324-4383-ba43-ca899ce85966" />
)

## Highlights

- Custom LRU cache implemented using a **dictionary and doubly linked list**.
- TTL-based cache expiration and thread-safe cache operations.
- Cache hit/miss, eviction, and response-time metrics.
- REST APIs built using FastAPI.
- Automated tests with pytest and GitHub Actions.
- Cache benchmark demonstrating the impact of repeated-query caching.

## Overview

Finding relevant information across multiple websites can involve repetitive searches and unnecessary navigation.

ResearchMate provides a centralized interface for searching topics, exploring article sources, and viewing curated technology briefings.

The backend uses an in-memory caching system to reuse previously retrieved search results when identical queries are requested again.

The project focuses on backend development, data structures, API integration, performance measurement, testing, and practical software engineering.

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

- **Dictionary:** Average O(1) key lookup.
- **Doubly linked list:** O(1) insertion, removal, and recency updates.
- **Sentinel nodes:** Head and tail nodes simplify linked-list operations.
- **Threading Lock:** Synchronizes cache operations.

| Property | Value |
|---|---|
| Default capacity | 100 entries |
| Default TTL | 600 seconds |
| Eviction policy | Least Recently Used |
| Storage | In-memory |
| Synchronization | Threading Lock |

### 4. TTL-Based Expiration

Cached entries have an expiration time.

- Expired entries are removed when accessed.
- Expired entries are treated as cache misses.
- Updating an existing entry refreshes its expiration time.
- Cache expiration uses a monotonic clock.

### 5. Cache Statistics and Search Metrics

The `/stats` endpoint exposes:

- Total search requests
- Cached and uncached requests
- Cache hits, misses, evictions, and hit rate
- Average cached response time
- Average uncached response time
- External API search attempts

Statistics are maintained in the current application process and reset when the process restarts.

### 6. Error Handling and Validation

- Pydantic-based request and response validation.
- Search query and result-count constraints.
- Handling of external API rate limits.
- Authentication and connection error handling.
- Timeout handling.
- Application logging.

### 7. Responsive Frontend

- HTML5, CSS3, and vanilla JavaScript.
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
          |
          v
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

**Backend**
- Python
- FastAPI
- Uvicorn
- Pydantic
- Octen Python SDK
- Threading and time modules
- python-dotenv

**Frontend**
- HTML5
- CSS3
- Vanilla JavaScript (ES6+)
- Fetch API

**Testing and Benchmarking**
- pytest
- HTTPX
- GitHub Actions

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

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS/Linux**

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

**Windows**

```powershell
Copy-Item .env.example .env
```

**macOS/Linux**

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

Backend: `http://127.0.0.1:8000`

Interactive API documentation: `http://127.0.0.1:8000/docs`

### 2. Start the frontend

Open another terminal from the project root:

```bash
python -m http.server 5500 --directory frontend
```

Open: `http://127.0.0.1:5500`

---

## API Reference

### 1. Search API

**Endpoint:** `GET /search`

Retrieves web search results for a given query.

| Parameter | Type | Default | Constraints |
|---|---|---|---|
| q | String | Required | Minimum 1 character |
| count | Integer | 3 | 1–10 |

Example:

```http
GET /search?q=Python&count=5
```

### 2. Daily Briefing API

**Endpoint:** `GET /daily-briefing`

Retrieves curated articles across four default categories.

Custom topics can be provided using the `topics` query parameter. Exactly four unique topics must be selected from the approved topic list.

Example:

```http
GET /daily-briefing
```

### 3. Statistics API

**Endpoint:** `GET /stats`

Returns cache statistics and search performance metrics.

Example response:

```json
{
  "total_search_requests": 4,
  "cached_requests": 3,
  "uncached_requests": 1,
  "cache": {
    "hits": 3,
    "misses": 1,
    "evictions": 0,
    "hit_rate": 75
  },
  "avg_cached_response_time_ms": 0.02,
  "avg_uncached_response_time_ms": 2165.73,
  "api_attempts": 1
}
```

The values above are illustrative. Actual values depend on application usage.

---

## Cache Benchmark

A benchmark script is included to compare repeated search operations with and without caching.

Run:

```bash
python -m benchmarks.benchmark_cache
```

### Sample benchmark result

```text
========== CACHE BENCHMARK ==========
Iterations: 20
Simulated API delay: 100 ms

Without cache: 101.88 ms
With cache:    5.02 ms

Average latency reduction: 95.07%
=====================================
```

**Interpretation:** In this simulated repeated-query benchmark, caching reduced average latency by approximately 95%.

This is a controlled demonstration using a simulated API delay, not a measurement of production API performance.

---

## Testing and Continuous Integration

The project includes automated tests for cache behaviour, search metrics, API behaviour, input validation, and error handling.

Run the test suite:

```bash
python -m pytest
```

Run with verbose output:

```bash
python -m pytest -v
```

### Latest test results

- **33 tests passed**
- 1 warning
- GitHub Actions workflow successfully executed.

Tests run automatically through GitHub Actions on pushes and pull requests to the main branch.

---

## Project Structure

```text
Octen/
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── backend/
│   ├── api/
│   │   └── routes/
│   ├── cache/
│   │   └── lru_cache.py
│   ├── core/
│   ├── schemas/
│   ├── services/
│   │   └── search_service.py
│   ├── logging_config.py
│   └── main.py
│
├── benchmarks/
│   └── benchmark_cache.py
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── app.js
│
├── tests/
│   ├── test_lru_cache.py
│   └── test_search_metrics.py
│
├── .env.example
├── .gitignore
├── requirements.txt
├── serve_frontend.py
└── README.md
```

---

## Current Limitations and Future Improvements

- **In-memory caching:** Cache data is lost when the backend process restarts.
- **Multiple workers:** Each worker process maintains its own independent cache.
- **External dependency:** Search functionality depends on the availability and rate limits of the Octen service.
- **Thumbnail availability:** Article images depend on metadata returned by the upstream search provider.

Potential future improvements:

- Introduce Redis for shared caching across multiple workers.
- Add persistent saved research collections.
- Support exporting research results to Markdown.
- Add configurable research topic subscriptions.

---

## Contributing

Suggestions, bug reports, and improvements are welcome.

You can open an issue or submit a pull request through the [GitHub repository](https://github.com/sai-coder1/Octen).

---

## Author

**Sai Tejaswini**  
B.Tech Computer Science and Engineering

- [GitHub](https://github.com/sai-coder1)
- [LinkedIn](https://www.linkedin.com/in/bhumireddy-saitejaswini/)

---

ResearchMate is an ongoing project focused on backend development, data structures, caching strategies, API integration, performance measurement, and practical software engineering.
