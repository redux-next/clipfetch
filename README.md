# ClipFetch

ClipFetch is a lightweight video downloader built with **Python, Flask, and yt-dlp**. Paste a supported public video URL into the web interface and ClipFetch attempts to download an available format as a file.

> **Responsible use:** Download only content you own, have permission to download, or are otherwise legally allowed to save. Respect the source website's terms, copyright, and applicable laws.

## Features

- Simple browser-based interface for submitting a video URL.
- Uses yt-dlp to extract and download an available video format.
- Prefers an MP4 format when available, with a fallback to another best available format.
- Disables playlist downloads so a submitted URL is treated as a single video.
- Generates a unique temporary filename for each download.
- Rejects non-HTTP(S), localhost, and private/non-public network destinations as a basic SSRF safeguard.
- Displays a friendly error message when a download cannot be completed.
- Deployable as a Flask WSGI app using Gunicorn.

## Tech stack

- **Backend:** Python 3, Flask
- **Downloader:** yt-dlp
- **Production server:** Gunicorn
- **Frontend:** HTML and CSS (Jinja templates)

## Project structure

```text
clipfetch/
├── app.py
├── requirements.txt
├── templates/
│   └── index.html
├── static/
│   └── style.css
├── downloads/          # Created automatically; temporary downloads
├── .gitignore
└── README.md
```

## Requirements

- Python 3.10 or newer
- pip
- Internet access to reach the source website

## Run locally

### 1. Clone the repository

```bash
git clone https://github.com/redux-next/clipfetch.git
cd clipfetch
```

### 2. Create and activate a virtual environment

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows PowerShell**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Start the development server

```bash
python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000).

For local development, Flask's built-in server is used. Do not use it as the production server.

## Deploy on Render

ClipFetch is configured for a Render **Python Web Service**.

| Render setting | Value |
|---|---|
| Runtime | Python |
| Branch | `main` |
| Build command | `pip install -r requirements.txt` |
| Start command | `gunicorn app:app --workers 2 --threads 4 --timeout 300` |

The Gunicorn dependency is included in `requirements.txt`. If you change the start command to use another server, make sure that server is also installed.

### Current hosted instance

[https://clipfetch-f3zl.onrender.com](https://clipfetch-f3zl.onrender.com)

Render free instances may spin down after inactivity, so the first request after a quiet period can take longer while the service starts.

## Troubleshooting

### `gunicorn: command not found`

Make sure `gunicorn>=23.0,<24.0` is present in `requirements.txt`, then commit and push the change. Render should rebuild the service automatically when auto-deploy is enabled.

### Build succeeds but the service does not start

Check the **runtime logs** in Render, not only the build logs. Confirm that:

- The start command is `gunicorn app:app --workers 2 --threads 4 --timeout 300`.
- The Flask application object is named `app` in `app.py`.
- All runtime dependencies are listed in `requirements.txt`.

### A video URL cannot be downloaded

A successful deployment does not guarantee that every source URL is supported. The source may block automated access, require authentication, change its page format, restrict the video, or not expose a downloadable format. Check the error displayed by ClipFetch and the server logs. Keep yt-dlp updated when appropriate.

### The site takes a while to load

On Render's free plan, an idle service may spin down. The next request can take longer while it wakes up.

## Security and production notes

This repository is a small demonstration project, not a hardened public download service. Before opening it to unrestricted public traffic:

- Replace the placeholder Flask secret key in `app.py` with a strong secret loaded from an environment variable.
- Disable Flask debug mode outside local development.
- Add request rate limits, download duration and file-size limits, and per-user concurrency limits.
- Review URL validation and DNS-rebinding protections; the current public-IP check is a basic safeguard, not a complete SSRF defense.
- Add cleanup for abandoned files in the `downloads/` directory and consider storage limits.
- Avoid exposing raw internal exception details to users in a production deployment.
- Monitor resource usage: video downloads can consume significant CPU, memory, bandwidth, and disk space.

ClipFetch does **not** intentionally bypass DRM, paywalls, authentication, or other access controls. Do not add cookies, browser profiles, or access-control workarounds to download restricted content.

## Development

Install dependencies in a virtual environment, make your changes, and test locally before pushing to `main`. With Render auto-deploy enabled, a successful push triggers a new deployment.

## License

No license has been specified yet. Unless a license is added to this repository, the source is not automatically granted permission for reuse, redistribution, or modification.
