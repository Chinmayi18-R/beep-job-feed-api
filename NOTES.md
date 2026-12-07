# Implementation Notes
- Fixed case-sensitive city normalization using casefold().
- Corrected experience parsing to use the lowest numeric value.
- Fixed case-sensitive duplicate detection using normalized keys.
- Added search by city, role and fresher eligibility.
- Implemented newest-first sorting using posted_on.
- Exposed the search functionality through a FastAPI REST endpoint.
- Added a health endpoint and interactive API documentation.
- All 20 automated tests passed locally, including 3 original tests.
- Preserved the original dataset and test cases; no records removed from the source.
