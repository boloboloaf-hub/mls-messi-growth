# Messi × MLS: The Impact

A source-led, interactive static site about Lionel Messi's impact on Major League Soccer beyond the pitch. The design takes its cues from Inter Miami's pink No. 10 shirt.

## Build

Install Python 3 and Plotly, then run:

```sh
python3 -m pip install plotly
python3 build_site.py
```

The generator writes four pages into `docs/`:

- `docs/index.html` — bold landing page with interactive impact cards
- `docs/tickets.html` — selected reported ticket-price and attendance milestones
- `docs/fans.html` — jersey rankings, MLS Season Pass sign-ups, and limits on new-fan estimates
- `docs/stars.html` — selected high-profile international arrivals from 2023–2026

## Evidence and interpretation

The site uses published MLS attendance figures and jersey rankings, reported MLS Season Pass subscription analytics, and published player-signing coverage. It does not derive ticket, merchandise, streaming, or transfer figures from `mls_matches.csv`, and no chart uses simulated observations. Sources are linked next to each chart and claim.

Public sources do not provide jersey unit counts or a verified number of people who became new U.S. soccer fans because of Messi. The site uses the published jersey rank and subscription sign-ups as observable signals, not as proxies for individual fan conversion. The star timeline is a curated set, not a complete transfer census. These documented outcomes are descriptive and do not establish that Messi alone caused them.
