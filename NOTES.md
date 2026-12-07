# Notes
- **What broke:** `min_years` used `nums[-1]` (upper bound, dropping `0-2 yrs`/`1-3 years`), `normalize_city` missed capitalized aliases, and `dedupe` used case-sensitive `(company, title, city)` keys.
- **What changed:** Fixed `normalize_city`, `min_years` (`min()`), and `dedupe` in `jobfeed/feed.py`, and added `search(jobs, city, role_contains, fresher_only)` sorted newest first by `posted_on`.
- **Backend & Frontend:** Added FastAPI `GET /jobs` (`jobfeed/api.py`, also serving `/` and `/data/jobs.json`) and mobile-first `index.html` reading `data/jobs.json` with city filter, search box, and URL query params.
- **Threw away:** Removed `nums[-1]` indexing and case-sensitive keys; filtered out non-fresher roles and duplicate posts at runtime while leaving `tests/` and `data/jobs.json` untouched.
- **Run tests:** `python -m pytest -q`
- **Run API + UI:** `python -m uvicorn jobfeed.api:app --reload` (UI: `http://127.0.0.1:8000/`, API: `http://127.0.0.1:8000/jobs?city=Pune&q=analyst`)
- **Run static UI only:** `python -m http.server 8000` (open `http://127.0.0.1:8000/?city=Pune&q=analyst`)
