# Listings Consistency Agent (Streamlit + XPath, no lxml build)

**This version removes `lxml`** and uses **pure-Python XPath** via [`elementpath`](https://pypi.org/project/elementpath/) + [`html5lib`](https://pypi.org/project/html5lib/).
That means it **builds cleanly on Python 3.13** on Streamlit Cloud without system packages.

## Features
- Dashboard: scrape Google/Apple/Bing/Yelp/Yahoo pages using **your XPaths** (not schema) and compare to **SSOT**
- Client Manager: add/edit clients, SSOT, and listing URLs
- XPath Manager: add/test multiple XPaths per site+field (priority-based)
- Yelp page type detection via a `detect` XPath per type
- Storage: SQLite by default (`data/app.db`)

## Deploy
- Works on Streamlit Cloud with Python 3.13 (no apt packages needed).
- Keep these at repo root:
  - `requirements.txt` (no lxml)
  - (optional) `runtime.txt` and `.python-version` if you want to force 3.11

