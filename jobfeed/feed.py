"""Load, clean, and search the small job feed."""
import json
import re


CITY_ALIASES = {
    "bangalore": "Bengaluru",
    "gurgaon": "Gurugram",
    "delhi": "New Delhi",
    "navi mumbai": "Mumbai",
}


def load(path="data/jobs.json"):
    with open(path, encoding="utf-8") as jobs_file:
        return json.load(jobs_file)


def normalize_city(city):
    """Normalize city names and apply the feed's common aliases."""
    city_name = str(city or "").strip()
    if not city_name:
        return ""
    return CITY_ALIASES.get(city_name.casefold(), city_name.title())


def min_years(experience):
    """Return the smallest accepted experience value, or ``None`` if unknown."""
    description = str(experience or "").lower()
    if "fresher" in description or "intern" in description:
        return 0
    years = re.findall(r"\d+", description)
    return min(map(int, years)) if years else None


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    years = min_years(job.get("experience"))
    return years is not None and years <= 1


def dedupe(jobs):
    """Remove repeated company/title/city listings, ignoring letter case."""
    seen, output = set(), []
    for job in jobs:
        key = (
            str(job.get("company", "") or "").strip().casefold(),
            str(job.get("title", "") or "").strip().casefold(),
            normalize_city(job.get("city")).casefold(),
        )
        if key not in seen:
            seen.add(key)
            output.append(job)
    return output


def fresher_feed(jobs):
    """Return unique fresher posts with normalized city names."""
    return [
        dict(job, city=normalize_city(job.get("city")))
        for job in dedupe(jobs)
        if is_fresher(job)
    ]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter jobs by city and title, returning newest posts first."""
    if fresher_only:
        results = fresher_feed(jobs)
    else:
        results = [
            dict(job, city=normalize_city(job.get("city")))
            for job in dedupe(jobs)
        ]

    if city:
        requested_city = normalize_city(city).casefold()
        results = [
            job for job in results
            if normalize_city(job.get("city")).casefold() == requested_city
        ]

    if role_contains:
        query = str(role_contains).strip().casefold()
        results = [
            job for job in results
            if query in str(job.get("title", "")).casefold()
        ]

    return sorted(
        results,
        key=lambda job: str(job.get("posted_on", "")),
        reverse=True,
    )
