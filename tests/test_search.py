
from jobfeed.feed import load, search, min_years


def test_city_filter():
    results = search(load(), city="PUNE")
    assert results
    assert all(job["city"] == "Pune" for job in results)


def test_case_insensitive_search():
    assert search(load(), role_contains="ANALYST") == search(
        load(), role_contains="analyst"
    )


def test_combined_filters():
    results = search(load(), city="Pune", role_contains="analyst")
    assert results
    assert all(
        job["city"] == "Pune"
        and "analyst" in job["title"].lower()
        for job in results
    )


def test_newest_first():
    results = search(load())
    dates = [job["posted_on"] for job in results]
    assert dates == sorted(dates, reverse=True)


def test_no_matching_jobs():
    assert search(load(), city="Unknown City") == []


def test_empty_dataset():
    assert search([]) == []


def test_fresher_eligibility():
    results = search(load())
    assert results
    assert all(
        min_years(job["experience"]) in (0, 1)
        for job in results
    )


def test_include_experienced_jobs():
    results = search(load(), fresher_only=False)
    assert any(
        min_years(job["experience"]) is not None
        and min_years(job["experience"]) > 1
        for job in results
    )


def test_city_aliases():
    assert search(load(), city="Bangalore") == search(
        load(), city="Bengaluru"
    )


def test_input_not_modified():
    jobs = load()
    original = [dict(job) for job in jobs]
    search(jobs)
    assert jobs == original
