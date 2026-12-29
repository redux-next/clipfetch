# ClipFetch — Flask Video Downloader

A small Flask app that accepts a public video URL and uses `yt-dlp` to download an available format.

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate       # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000

## Notes

- Supports only sources/formats that the installed `yt-dlp` version can access.
- It cannot guarantee that every video or website will work.
- Use only for videos you own, have permission to download, or that are otherwise legally downloadable.
- It does not bypass DRM, paywalls, login restrictions, or other access controls.
- For production, set a strong `SECRET_KEY`, turn off debug mode, add rate limits and download size/time limits, and deploy behind a production WSGI server.
- Some websites prohibit downloading in their terms even when a video is publicly viewable. Follow applicable law and each site's terms.
