# Walk-in-Customer-Data

A React web app for recording Walk-In Customer information for watch servicing (Rolex/Tudor), converted from the original Tkinter desktop app. Data is stored locally in the browser (`localStorage`).

## Features

- Customer & watch intake form (model, serial, dial, bracelet, screws, links, notes)
- Type of Service selection with conditional fields:
  - **Link Adjustments** — Added/Removed + number of links
  - **Estimation** — Quoted Price (SAR)
- Client-side validation matching the original desktop app's rules
- Records saved to the browser's `localStorage`, no backend required

## Development

```bash
npm install
npm run dev
```

## Build

```bash
npm run build
npm run preview
```

## Deployment (Vercel)

This is a static Vite/React app and deploys to Vercel with zero extra configuration:

1. Import the repository in [Vercel](https://vercel.com/new).
2. Framework preset: **Vite** (auto-detected via `vercel.json`).
3. Build command: `npm run build` — Output directory: `dist`.
4. Deploy.

The included `vercel.json` pins the build/output settings and adds a SPA rewrite so any path serves `index.html`.

## Legacy Tkinter app

The original Python/Tkinter/SQLite desktop application this project was converted from is kept for reference in [`legacy-tkinter/`](./legacy-tkinter).
