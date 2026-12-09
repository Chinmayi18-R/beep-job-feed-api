
# Beep Job Feed API

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-REST%20API-009688)
![Testing](https://img.shields.io/badge/Testing-Pytest-green)
[![Python CI](https://github.com/Chinmayi18-R/beep-job-feed-api/actions/workflows/ci.yml/badge.svg)](https://github.com/Chinmayi18-R/beep-job-feed-api/actions)

A lightweight, tested REST API developed for the **Beep Engineering Hiring Challenge — Backend Track**.

## Overview

The application cleans, deduplicates, filters and searches job listings to help freshers discover relevant employment opportunities from a dataset of 325 fictional job postings.

The solution addresses the original data-cleaning bugs, implements a searchable HTTP API and improves fresher eligibility handling to prevent valid opportunities from being discarded during deduplication.

## Key Features

- Case-insensitive city normalization and alias handling.
- Accurate minimum experience extraction.
- Case-insensitive duplicate job detection.
- Fresher-first filtering to preserve eligible job opportunities.
- City and role-based search.
- Configurable fresher eligibility filtering.
- Newest-first sorting.
- REST API with interactive Swagger documentation.
- Automatic query parameter validation.
- Health check endpoint.
- Automated unit and API integration tests.
- Continuous integration using GitHub Actions.

## Dataset Analysis and Improvements

| Metric | Count |
|--------|------:|
| Original job listings | 325 |
| Unique job listings | 231 |
| Duplicate listings identified | 94 |
| Duplicate groups with conflicting eligibility | 28 |
| Fresher listings before additional improvement | 164 |
| Fresher listings after proposed filtering improvement | 176 |
| Additional eligible listings recovered | 12 |
| Improvement in fresher feed | 7.32% |

### Additional Bug Identified

During dataset analysis, duplicate job listings were found to contain conflicting experience requirements.

Removing duplicates before checking fresher eligibility could discard valid fresher opportunities when an experienced listing appeared first.

### Solution

The fresher feed now filters eligible jobs before performing deduplication.

Previous approach:

    Raw Jobs
        |
    Remove Duplicates
        |
    Filter Fresher Jobs
        |
    164 Eligible Listings

Improved approach:

    Raw Jobs
        |
    Filter Fresher Jobs
        |
    Remove Duplicates
        |
    176 Eligible Listings (dataset comparison)

This change addresses a practical edge case related to the original problem of freshers missing from the feed.

The original dataset remains unchanged.

## Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Core business logic |
| FastAPI | REST API framework |
| Uvicorn | ASGI application server |
| Pytest | Automated testing |
| HTTPX | API integration testing |
| JSON | Job listing data source |
| Git | Version control |
| GitHub Actions | Continuous integration |

## Architecture

    Client / Swagger UI
            |
            v
    FastAPI Application (main.py)
            |
            v
    Search and Filtering Logic (jobfeed/feed.py)
            |
            v
    Job Dataset (data/jobs.json)

The application separates business logic from HTTP request handling to improve maintainability, reusability and independent testing.

The dataset is loaded once when the API starts, avoiding repeated file reads for individual requests.

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/Chinmayi18-R/beep-job-feed-api.git
cd beep-job-feed-api
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

Windows CMD:

```cmd
.venv\Scripts\activate.bat
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux / macOS:

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Start the Application

```bash
python -m uvicorn main:app --reload
```

The application runs locally at:

http://127.0.0.1:8000

## API Documentation

Interactive Swagger documentation:

http://127.0.0.1:8000/docs

Alternative ReDoc documentation:

http://127.0.0.1:8000/redoc

Swagger UI allows users to explore and test API endpoints directly from the browser.

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Redirect to Swagger documentation |
| GET | `/jobs` | Search and filter job listings |
| GET | `/health` | Check application health |
| GET | `/docs` | Interactive API documentation |
| GET | `/redoc` | Alternative API documentation |

## Query Parameters

| Parameter | Type | Description | Default |
|-----------|------|-------------|---------|
| city | String | Filter by normalized city name | None |
| q | String | Case-insensitive job title search | None |
| fresher_only | Boolean | Return only fresher-eligible jobs | true |

All query parameters are optional.

## Example Requests

### Get All Fresher Jobs

```http
GET /jobs
```

### Filter by City

```http
GET /jobs?city=Pune
```

### Search by Role

```http
GET /jobs?q=analyst
```

### Combine City and Role Filters

```http
GET /jobs?city=Pune&q=analyst
```

### Search Using a City Alias

```http
GET /jobs?city=Bangalore
```

Bangalore is normalized to Bengaluru.

### Include Experienced Job Listings

```http
GET /jobs?fresher_only=false
```

### Check Application Health

```http
GET /health
```

## Example API Response

Request:

```http
GET /jobs?city=Pune&q=analyst
```

Illustrative response:

```json
[
  {
    "id": "J156",
    "title": "Data Analyst",
    "company": "Acme Labs",
    "city": "Pune",
    "experience": "0-2 yrs",
    "posted_on": "2026-11-13",
    "url": "https://jobs.example.com/156"
  }
]
```

Successful requests return HTTP 200 with a JSON array of matching job listings, sorted newest first.

## Error Handling

| Scenario | HTTP Status | Response |
|----------|-------------|----------|
| Successful request | 200 | Matching job listings |
| No matching jobs | 200 | Empty JSON array |
| Invalid boolean parameter | 422 | Validation error |
| Successful health check | 200 | Healthy status |

## Core Business Logic

The `jobfeed/feed.py` module contains the following functions:

| Function | Responsibility |
|----------|----------------|
| `load()` | Load job listings from JSON |
| `normalize_city()` | Normalize city names and aliases |
| `min_years()` | Extract minimum required experience |
| `is_fresher()` | Determine fresher eligibility |
| `dedupe()` | Remove duplicate job listings |
| `fresher_feed()` | Generate unique fresher-eligible listings |
| `search()` | Apply filters and return sorted results |

The required search function signature is preserved:

```python
search(jobs, city=None, role_contains=None, fresher_only=True)
```

## Automated Testing

Run the complete test suite:

```bash
python -m pytest -q
```

For detailed test results:

```bash
python -m pytest -v
```

The test suite includes the original assignment tests, additional search tests and API integration tests.

### Test Coverage

- Case-insensitive city normalization.
- City alias handling.
- Minimum experience extraction.
- Duplicate detection.
- City and role-based filtering.
- Combined search filters.
- Fresher eligibility.
- Inclusion of experienced jobs.
- Empty datasets.
- No matching results.
- Newest-first sorting.
- Original input preservation.
- HTTP endpoint behavior.
- Invalid query parameter validation.
- Application health checks.

The original assignment tests have been preserved without modification.

The verified baseline suite contains 20 passing tests, including all three original assignment tests.

## Continuous Integration

GitHub Actions automatically runs the test suite on pushes and pull requests targeting the main branch.

The CI workflow performs the following steps:

1. Checks out the repository.
2. Configures Python.
3. Installs project dependencies.
4. Executes the automated test suite.

Workflow configuration:

`.github/workflows/ci.yml`

View workflow results:

https://github.com/Chinmayi18-R/beep-job-feed-api/actions

## Project Structure

```text
beep-job-feed-api/
├── .github/
│   └── workflows/
│       └── ci.yml
├── data/
│   └── jobs.json
├── jobfeed/
│   ├── __init__.py
│   └── feed.py
├── tests/
│   ├── test_feed.py
│   ├── test_search.py
│   └── test_api.py
├── main.py
├── requirements.txt
├── NOTES.md
├── ISSUE.md
├── .gitignore
└── README.md
```

## Original Bug Fixes

- Fixed case-sensitive city normalization using `casefold()`.
- Corrected experience parsing to select the lowest numeric value.
- Fixed case-sensitive duplicate detection using normalized company, title and city keys.
- Prevented eligible fresher listings from being discarded by filtering before deduplication.
- Preserved the original dataset and original test cases.

## Design Decisions

- Separated business logic from the API layer.
- Used normalized comparison keys for consistent filtering.
- Used a set for efficient duplicate detection.
- Applied fresher eligibility filtering before deduplication.
- Preserved the first eligible occurrence within duplicate groups.
- Used FastAPI for automatic validation and API documentation.
- Loaded the static dataset once at application startup.
- Avoided unnecessary database and infrastructure dependencies.
- Added automated testing and continuous integration.
- Preserved the original assignment function names.

## Performance Considerations

- Duplicate detection uses a set with average constant-time membership checks.
- Filtering and deduplication require linear traversal of the dataset.
- Sorting matching results requires O(k log k) time, where k is the number of matching listings.
- Loading the dataset once avoids repeated disk reads for each API request.

## Current Limitations

- The application uses a static JSON dataset.
- Dataset changes require restarting the API.
- Duplicate detection uses normalized company, title and city as its identity key.
- The first eligible occurrence is retained within duplicate groups.
- Experience parsing is designed around the formats present in the supplied dataset.
- The API does not currently implement pagination.

## Future Improvements

- Pagination for larger datasets.
- Database integration for dynamic job listings.
- Caching for frequently requested searches.
- Structured logging and monitoring.
- Automated application deployment.

## Assignment Compliance

| Backend Requirement | Implementation |
|---------------------|----------------|
| Fix minimum experience parsing | Implemented |
| Fix case-sensitive city cleaning | Implemented |
| Fix duplicate cleaning | Implemented |
| Preserve original tests | Preserved |
| Implement required search function | Implemented |
| Support city and role filtering | Implemented |
| Expose GET /jobs endpoint | Implemented |
| Return JSON sorted newest first | Implemented |
| Provide implementation notes | Included in NOTES.md |

## Assignment

**Beep Engineering Hiring Challenge — Backend Track**

Original assignment requirements are available in [ISSUE.md](ISSUE.md).

Implementation decisions and bug fixes are documented in [NOTES.md](NOTES.md).

## Author

**Chinmayi R M**

GitHub: https://github.com/Chinmayi18-R
