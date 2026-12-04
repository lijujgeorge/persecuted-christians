# Jeremiah Project

Heartbreak about acts of violence against Christians worldwide. A simple static website that highlights acts of violence against Christians worldwide, drawing from X (Twitter) posts and reports by organizations like Open Doors and International Christian Concern.

## Hosting

The site is hosted on GitHub Pages: https://lijujgeorge.github.io/persecuted-christians/

Pushing changes to the `main` branch of this repository republishes the site automatically.

## Updating content

- Incident data is embedded in `script.js` (the `DATA` object), so no fetch is needed. `data.json` is kept as a matching copy.
- To update content, edit the `DATA` object in `script.js` (and keep `data.json` in sync), then commit and push.

## Infinite scroll

- The page loads the newest reports first, then older reports as the user scrolls down.
- All data is client-side, embedded in `script.js`.

## Updating data.json

Structure is straightforward. Add new objects to the `"incidents"` array. Set `"isRecent": true` for items within the last ~24 hours to highlight them at the top.

Example fields:
- date, location, title, summary, source, url, isRecent (boolean), region, flag (emoji)

## Disclaimer

This site aggregates publicly reported information. Always cross-check primary sources. Numbers come primarily from Open Doors World Watch List 2026 and contemporaneous local reporting.

Built as a static site for easy sharing.
