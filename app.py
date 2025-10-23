from flask import Flask, render_template, request, jsonify
from pathlib import Path
import json

app = Flask(__name__)

DATA_FILE = Path(__file__).parent / "data" / "programs.json"

def load_programs():
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/programs")
def api_programs():
    zip_query = (request.args.get("zip") or "").strip()
    category = (request.args.get("category") or "").strip().lower()
    programs = load_programs()

    def matches(p):
        ok_zip = (not zip_query) or (zip_query == str(p.get("zip", "")))
        ok_cat = (not category) or (category == p.get("category", "").lower())
        return ok_zip and ok_cat

    results = [p for p in programs if matches(p)]
    return jsonify({"count": len(results), "items": results})

if __name__ == "__main__":
    # Enable debug for local development demo
    app.run(host="127.0.0.1", port=5000, debug=True)
