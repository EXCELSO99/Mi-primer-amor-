import os
from flask import Flask, render_template, send_from_directory

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/audio/<path:filename>")
def audio(filename):
    audio_dir = os.path.join(app.root_path, "static", "audio")
    return send_from_directory(audio_dir, filename)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
