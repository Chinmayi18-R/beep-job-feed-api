# Implementation Notes
- Fixed case-sensitive city normalization using casefold().
- Corrected experience parsing to use the lowest numeric value.
- Fixed duplicate detection using normalized company, title and city keys.
- Filtered fresher eligibility before deduplication to preserve eligible listings.
- Recovered 12 additional eligible listings in the dataset comparison (164 to 176).
- Added city, role and fresher filters with newest-first sorting.
- Implemented a FastAPI REST endpoint, Swagger documentation and health check.
- Added automated tests and GitHub Actions CI.
- Preserved the original dataset and original tests; no source records discarded.