
"""Job feed cleaning, fresher eligibility and search functionality."""

import json
import re


CITY_ALIASES = {
    "bangalore": "Bengaluru",
    "gurgaon": "Gurugram",
    "delhi": "New Delhi",
    "navi mumbai": "Mumbai",
}


def load(path="data/jobs.json"):
    """Load job listings from a JSON file."""
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def normalize_city(city):
    """Normalize city names and aliases."""
    c = city.strip()
    return CITY_ALIASES.get(c.casefold(), c.title())


def min_years(experience):
    """Return the minimum required years of experience."""
    e = experience.lower()

    if "fresher" in e or "intern" in e:
        return 0

    nums = re.findall(r"\d+", e)

    return min(map(int, nums)) if nums else None


def is_fresher(job):
    """Check whether a job accepts candidates with 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1


def dedupe(jobs):
    """Remove duplicate jobs using company, title and normalized city."""
    seen, out = set(), []

    for j in jobs:
        k = (
            j["company"].strip().casefold(),
            j["title"].strip().casefold(),
            normalize_city(j["city"]).casefold(),
        )

        if k not in seen:
            seen.add(k)
            out.append(j)

    return out


def fresher_feed(jobs):
    """Return unique fresher jobs with normalized cities."""
    eligible_jobs = [j for j in jobs if is_fresher(j)]

    return [
        dict(j, city=normalize_city(j["city"]))
        for j in dedupe(eligible_jobs)
    ]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Search unique jobs and return results sorted newest first."""

    if fresher_only:
        results = fresher_feed(jobs)
    else:
        results = [
            dict(j, city=normalize_city(j["city"]))
            for j in dedupe(jobs)
        ]

    if city and city.strip():
        target_city = normalize_city(city).casefold()

        results = [
            job for job in results
            if job["city"].casefold() == target_city
        ]

    if role_contains and role_contains.strip():
        keyword = role_contains.strip().casefold()

        results = [
            job for job in results
            if keyword in job["title"].casefold()
        ]

    return sorted(
        results,
        key=lambda job: job.get("posted_on", ""),
        reverse=True,
    )
