import json
import os

from flask import Flask, request

app = Flask(__name__)
OUT_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "test-report.json")


@app.get("/")
def home():
    return "Test report receiver is running."


@app.post("/report")
def report():
    data = request.get_json(silent=True)
    if data is None:
        return "Invalid JSON", 400
    with open(OUT_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    print(f"[RECEIVED] status={data.get('overall_status')} summary={data.get('summary')} "
          f"commit={data.get('commit_sha')} -> saved {OUT_FILE}", flush=True)
    return "Report saved", 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
