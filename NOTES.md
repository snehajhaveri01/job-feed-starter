# Notes
- **Broke:** experience ranges kept the upper value; city aliases and duplicate matching were case-sensitive.
- **Fixed:** use the lowest experience value, normalize city aliases, and dedupe without case sensitivity.
- **Backend:** added `search(...)` and a dependency-free `GET /jobs` JSON endpoint, sorted newest first.
- **Frontend:** added a mobile-first fresher feed with city and text filters plus clearer, thumb-friendly job cards.
- **Kept:** all 325 fictional listings; no source posts were removed.
- **Skipped:** framework scaffolding and frontend dependencies; static HTML/CSS/JS and Python's standard library were enough.
