from pathlib import Path
from urllib.parse import urlparse
import ipaddress
import socket
import uuid

from flask import Flask, render_template, request, send_file, flash, redirect, url_for, after_this_request
import yt_dlp

app = Flask(__name__)
app.secret_key = "change-this-secret-before-deployment"
DOWNLOAD_DIR = Path("downloads")
DOWNLOAD_DIR.mkdir(exist_ok=True)

def validate_public_url(raw_url: str) -> str:
    """Accept public HTTP(S) URLs only; reject localhost/private network targets."""
    url = raw_url.strip()
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        raise ValueError("Enter a valid http:// or https:// video URL.")

    host = parsed.hostname.lower()
    if host in {"localhost", "localhost.localdomain"}:
        raise ValueError("Local and private network URLs are not allowed.")

    try:
        addresses = socket.getaddrinfo(host, None)
        for item in addresses:
            ip = ipaddress.ip_address(item[4][0])
            if not ip.is_global:
                raise ValueError("Local and private network URLs are not allowed.")
    except socket.gaierror:
        raise ValueError("The URL host could not be reached.")

    return url

@app.get("/")
def index():
    return render_template("index.html")

@app.post("/download")
def download():
    raw_url = request.form.get("url", "")
    try:
        url = validate_public_url(raw_url)
        job_id = uuid.uuid4().hex
        output_template = str(DOWNLOAD_DIR / f"{job_id}.%(ext)s")

        options = {
            "outtmpl": output_template,
            "format": "best[ext=mp4]/best",
            "noplaylist": True,
            "quiet": True,
            "no_warnings": True,
            "restrictfilenames": True,
            # Do not add cookies, browser profiles, or DRM workarounds.
        }

        with yt_dlp.YoutubeDL(options) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = Path(ydl.prepare_filename(info))

        # Some formats may be merged to mp4; locate the actual downloaded file.
        if not filename.exists():
            candidates = list(DOWNLOAD_DIR.glob(f"{job_id}.*"))
            if not candidates:
                raise RuntimeError("The download did not produce a file.")
            filename = candidates[0]

        @after_this_request
        def remove_file(response):
            try:
                filename.unlink(missing_ok=True)
            except OSError:
                pass
            return response

        return send_file(
            filename,
            as_attachment=True,
            download_name=filename.name,
            conditional=True,
        )

    except Exception as exc:
        flash(f"Could not download this video: {str(exc)[:300]}", "error")
        return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)