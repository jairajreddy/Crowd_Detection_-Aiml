from flask import (
    Flask,
    render_template,
    Response,
    jsonify,
    request,
    redirect,
    url_for
)
from werkzeug.utils import secure_filename
import os

from yolo_stream import generate_frames, get_count
from video_processor import process_video
from analytics import build_summary
from heatmap_generator import generate_heatmap
from report_generator import generate_report

app = Flask(__name__)

# Upload folder
UPLOAD_FOLDER = os.path.join("static", "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Global variables to store latest results
latest_summary = None
latest_heatmap = None
latest_report = None


# Home page
@app.route("/")
def index():
    return render_template("index.html")


# Live webcam stream
@app.route("/video_feed")
def video_feed():
    return Response(
        generate_frames(),
        mimetype="multipart/x-mixed-replace; boundary=frame"
    )


# Current live count
@app.route("/count")
def count():
    return jsonify({"count": get_count()})


# Upload page + processing
@app.route("/upload", methods=["GET", "POST"])
def upload_video():
    global latest_summary, latest_heatmap, latest_report

    if request.method == "POST":
        if "video" not in request.files:
            return redirect(request.url)

        file = request.files["video"]

        if file.filename == "":
            return redirect(request.url)

        # Save uploaded video
        filename = secure_filename(file.filename)
        save_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
        file.save(save_path)

        # Process timeline analytics
        results = process_video(save_path)
        latest_summary = build_summary(results)

        # Generate heatmap
        latest_heatmap = generate_heatmap(save_path)

        # Generate downloadable report
        latest_report = generate_report(latest_summary)

        # Open dashboard
        return redirect(url_for("dashboard"))

    return render_template("upload.html")


# Analytics dashboard
@app.route("/dashboard")
def dashboard():
    if latest_summary is None:
        return redirect(url_for("upload_video"))

    return render_template(
        "dashboard.html",
        summary=latest_summary,
        heatmap=latest_heatmap,
        report=latest_report
    )


if __name__ == "__main__":
    app.run(debug=True)