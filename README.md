# Persecuted Christians Tracker

A simple static website that highlights acts of violence against Christians worldwide, drawing from X (Twitter) posts and reports by organizations like Open Doors and International Christian Concern.

## How to use (OneDrive)

1. Download or copy the entire folder (`index.html`, `style.css`, `script.js`, `data.json`, and this README).
2. Upload the folder to a shared OneDrive location.
3. Users open `index.html` in a browser (or share the link if OneDrive allows direct HTML viewing).

## Auto-refresh

- Every time the page loads, it fetches `data.json` with a cache-busting query string.
- To update content: edit or replace `data.json` with newer incidents. On next page load, users see the fresh data.
- For more frequent updates, you can manually refresh the JSON or use a simple automation (e.g., a bot that overwrites data.json periodically).

## Infinite scroll

- The page loads recent items first, then more as the user scrolls down.
- All data is client-side from the single JSON file.

## Updating data.json

Structure is straightforward. Add new objects to the `"incidents"` array. Set `"isRecent": true` for items within the last ~24 hours to highlight them at the top.

Example fields:
- date, location, title, summary, source, url, isRecent (boolean), region

## Disclaimer

This site aggregates publicly reported information. Always cross-check primary sources. Numbers come primarily from Open Doors World Watch List 2026 and contemporaneous local reporting.

Built as a static site for easy sharing.
