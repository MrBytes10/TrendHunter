```markdown
# TrendHunter

- A small Python Script that uses Google Trends (via `pytrends`) to fetch what products customers are searching most around a given industry e.g HealthCare, AI, Education..etc.
- It gets "rising" related queries for a list of broad industries and save a human-readable report to disk.

## Quick Links
- [TrendHunter.py](TrendHunter.py)
- [trend_results.txt](trend_results.txt)
- [trend_results_v1.txt](trend_results_v1.txt)

## Features
- Query Google Trends for a list of broad industries.
- Collect "rising" related queries (breakout trends).
- Print results to console and save to a versioned text file (`trend_results.txt`, `trend_results_v1.txt`, ...).
- Simple file versioning handled by `get_unique_filename()`.

## Prerequisites
- Python 3.7+
- Internet access (Google Trends)
- pip packages:
  - `pytrends`
  - `pandas`

### Install Dependencies
```bash
pip install pytrends pandas
```

## Files
- **TrendHunter.py** — main script with the following functions:
  - `get_unique_filename()` — returns a non-colliding filename by appending `_vN` if needed.
  - `industries` — the list of industries queried.
  - `pytrends` — the TrendReq instance used to fetch data.
  - `related_queries` — data returned from pytrends.
- **trend_results.txt** — example output produced by the script.
- **trend_results_v1.txt** — example versioned output.

## Usage

### Step 1: Configure Industries
Edit the industries list in TrendHunter.py if you want different categories:
```python
industries = ["Artificial Intelligence", "SaaS", "Automation", "Remote Work"]
```

### Step 2: Set Geographic Region (Optional)
Change the geo parameter in the payload:
```python
pytrends.build_payload(industries, geo='US')  # use 'KE' for Kenya, etc.
```

### Step 3: Run the Script
```bash
python TrendHunter.py
```

### Step 4: Review Output
- Console displays each industry's top rising queries.
- A file named trend_results.txt is created; if it already exists, the script will create trend_results_v1.txt, `trend_results_v2.txt`, etc.

## Notes & Tips
- Keep the `industries` entries broad (categories, not specific product names).
- Google Trends may throttle or return limited data for low-volume terms; the script handles missing/rising data and writes a message when data is insufficient.
- If you need more robust error handling, consider adding try/except around the pytrends calls and exponential backoff for rate limits.
- If running behind a proxy or in a region with restricted access, configure `TrendReq` accordingly (see [pytrends documentation](https://github.com/GeneralMills/pytrends)).

## Troubleshooting

**"Not enough data." appears in output**
- This occurs when pytrends returns no results for an industry.

**Import errors for pytrends or pandas**
- Ensure both packages are installed: `pip install pytrends pandas`

**Google blocks requests**
- Try spacing out runs or using a proxy.
- Add delays between requests using `time.sleep()`.

## Example Output
See trend_results.txt and trend_results_v1.txt for a saved example of the report format.

## License
MIT — adapt as needed.

---

*Done: January, 2026*
