# Notes
- Broken: experience ranges used the upper value, city aliases were case-sensitive, and duplicate keys were case-sensitive.
- Changed: fresher detection now uses the lowest experience value; city normalization and duplicate keys ignore case.
- Added: `search` filters the normalized feed and sorts by newest `posted_on` date.
- Added: `python3 -m jobfeed.server` serves JSON at `/jobs` with `city` and `q` filters.
- Threw away: a third-party framework option; the standard library is enough for this small API.
