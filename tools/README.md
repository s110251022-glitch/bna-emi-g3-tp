# tools — daily data sync

`build_site.py` rebuilds `index.html` from `template.html` + `seed.json` + the main site's database export.
It runs once a day (about 06:50 Taipei) after the BNA Agent's news update, and only changes data.

- Layout and features live in `template.html`; data lives in `seed.json` plus the daily export.
- Only review **status** is published. Reviewer names, account IDs and comments are never copied, and the template's reviewer-ID map is empty.
- No API keys or secrets are used or stored.
