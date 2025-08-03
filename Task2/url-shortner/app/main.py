from flask import Flask, request, jsonify, redirect, abort
from app.storage import URLStorage
from app.utils import generate_code, is_valid_url

app = Flask(__name__)
store = URLStorage()
BASE_URL = "http://localhost:5000"

@app.route("/api/shorten", methods=["POST"])
def shorten_url():
    data = request.get_json()
    if not data or "url" not in data:
        return jsonify({"error": "Missing URL"}), 400

    long_url = data["url"]
    if not is_valid_url(long_url):
        return jsonify({"error": "Invalid URL"}), 400

    short_code = generate_code()
    while store.get(short_code):
        short_code = generate_code()

    store.save(short_code, long_url)
    return jsonify({
        "short_code": short_code,
        "short_url": f"{BASE_URL}/{short_code}"
    }), 201

@app.route("/<short_code>", methods=["GET"])
def redirect_url(short_code):
    entry = store.get(short_code)
    if not entry:
        abort(404)
    store.increment_clicks(short_code)
    return redirect(entry["url"])

@app.route("/api/stats/<short_code>", methods=["GET"])
def stats(short_code):
    entry = store.get(short_code)
    if not entry:
        return jsonify({"error": "Short code not found"}), 404

    return jsonify({
        "url": entry["url"],
        "clicks": entry["clicks"],
        "created_at": entry["created_at"].isoformat()
    })
