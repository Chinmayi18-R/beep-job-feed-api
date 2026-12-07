
# Beep Job Feed API

A lightweight REST API developed for the Beep Engineering Hiring Challenge — Backend Track.

## Overview

The application cleans, filters and searches job listings, helping freshers discover relevant job opportunities from a dataset of 325 fictional job postings.

## Features

- Case-insensitive city normalization and alias handling
- Accurate minimum experience calculation
- Duplicate job removal
- Fresher eligibility filtering
- City and role-based search
- Newest-first sorting
- REST API with interactive Swagger documentation
- Health check endpoint
- 20 passing automated tests

## Technology Stack

- Python
- FastAPI
- Uvicorn
- Pytest
- HTTPX
- JSON

## Architecture

    Client
      |
    FastAPI (main.py)
      |
    Search Logic (jobfeed/feed.py)
      |
    Dataset (data/jobs.json)

Business logic is separated from the API layer to improve maintainability, reusability and independent testing.

## Installation (Windows CMD)

Create a virtual environment:

    python -m venv .venv

Activate the virtual environment:

    .venv\Scripts\activate.bat

Install the required dependencies:

    python -m pip install -r requirements.txt

## Run the Application

Start the FastAPI server:

    python -m uvicorn main:app --reload

## API Documentation

Open the following URL in your browser:

http://127.0.0.1:8000/docs

Swagger UI provides interactive documentation for testing the API endpoints.

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /jobs | Search and filter job listings |
| GET | /health | Check application health |
| GET | /docs | Interactive API documentation |

## Query Parameters

| Parameter | Description | Default |
|-----------|-------------|---------|
| city | Filter jobs by city | None |
| q | Search by job title | None |
| fresher_only | Return fresher-eligible jobs | true |

## Example Requests

Search for analyst jobs in Pune:

    GET /jobs?city=Pune&q=analyst

Search for jobs in Bengaluru:

    GET /jobs?city=Bengaluru

Include experienced job opportunities:

    GET /jobs?fresher_only=false

Check application health:

    GET /health

## Example API Response

Request:

    GET /jobs?city=Pune&q=analyst

Response (200 OK):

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

## Automated Testing

Run the complete test suite:

    python -m pytest -q

### Verified Local Test Results

| Test Category | Passed |
|---------------|--------|
| Original assignment tests | 3 |
| Search functionality tests | 10 |
| API integration tests | 7 |
| Total | 20 |

All 20 tests passed successfully during local testing.

The tests cover city normalization, experience parsing, duplicate detection, search filters, date sorting, empty results and API input validation.

## Project Structure

    job-feed-starter/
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

## Bug Fixes

- Fixed case-sensitive city normalization.
- Corrected minimum experience extraction.
- Improved duplicate detection using normalized keys.
- Preserved the original assignment test cases.

## Design Decisions

- Separated business logic from HTTP request handling.
- Used case-insensitive comparisons for consistent filtering.
- Used a set for efficient duplicate detection.
- Preserved the original dataset.
- Avoided unnecessary database dependencies.
- Added automated tests to improve reliability.
- Added a health endpoint for application monitoring.

## Future Improvements

- Pagination for larger datasets.
- Database integration for dynamic job listings.
- Caching for frequently requested searches.
- Continuous integration and automated deployment.

## Assignment

Beep Engineering Hiring Challenge — Backend Track.

Original assignment requirements are available in ISSUE.md.
