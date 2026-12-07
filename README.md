# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests with `pip install pytest && pytest -q`. See `ISSUE.md` for the task details.

## Backend API

Start the standard-library HTTP server from the project directory:

```sh
python3 -m jobfeed.server
```

The API is available at `http://127.0.0.1:8000/jobs`. Filter by city and title
with `GET /jobs?city=Pune&q=analyst`; results contain fresher posts sorted by
`posted_on`, newest first. The Python helper also supports all posts with
`search(jobs, fresher_only=False)`.
