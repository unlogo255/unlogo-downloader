from flask import Flask, request, send_file, send_from_directory, jsonify
import yt_dlp
import os
import uuid

app = Flask(__name__)
os.makedirs("downloads", exist_ok=True)

@app.route("/")
def home():
    return send_from_directory(".", "unlogo.html")

@app.route("/logo.png")
def logo():
    return send_from_directory(".", "logo.png")

@app.route("/download", methods=["POST"])
def download():
    data = request.get_json()
    url = data.get("url", "").strip()
    quality = data.get("quality", "best")

    if not url:
        return jsonify({"error": "Weka link kwanza"}), 400

    if quality == "720":
        fmt = "best[height<=720][ext=mp4]/best[height<=720]/best"
    elif quality == "480":
        fmt = "best[height<=480][ext=mp4]/best[height<=480]/best"
    elif quality == "audio":
        fmt = "bestaudio/best"
    else:
        fmt = "best[ext=mp4]/best"

    jina = str(uuid.uuid4())
    options = {
        "outtmpl": f"downloads/{jina}.%(ext)s",
        "format": fmt,
        "noplaylist": True,
        "quiet": True,
    }

    try:
        with yt_dlp.YoutubeDL(options) as ydl:
            info = ydl.extract_info(url, download=True)
            file_path = ydl.prepare_filename(info)

        return send_file(file_path, as_attachment=True, download_name="unlogo-video.mp4")
    except Exception:
        return jsonify({"error": "Imeshindikana. Hakikisha link ni sahihi na video ni ya public."}), 400

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
