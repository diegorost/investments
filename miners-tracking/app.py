"""
Miners Tracker - Flask dashboard for the Daily Gold model portfolio.

Run locally:
    pip install -r requirements.txt
    python app.py          # http://127.0.0.1:5000
"""

import threading
import time
import webbrowser
from datetime import datetime

from flask import Flask, jsonify, render_template, request

from companies import CASH_WEIGHT, COMPANIES, REBUY
from tracker import build_rows

CACHE_TTL_SECONDS = 5 * 60  # match the page auto-refresh so each reload gets fresh prices

app = Flask(__name__)

_lock = threading.Lock()
_cache = {"portfolio": None, "rebuy": None, "updated": None, "fetched_at": 0.0}


def get_rows(force=False):
    """Return (portfolio_rows, rebuy_rows, updated_text), refreshing from Yahoo when stale."""
    with _lock:
        stale = time.time() - _cache["fetched_at"] > CACHE_TTL_SECONDS
        if force or _cache["portfolio"] is None or stale:
            _cache["portfolio"] = build_rows(COMPANIES)
            _cache["rebuy"] = build_rows(REBUY)
            _cache["fetched_at"] = time.time()
            _cache["updated"] = datetime.now().strftime("%Y-%m-%d %H:%M")
        return _cache["portfolio"], _cache["rebuy"], _cache["updated"]


@app.route("/")
def index():
    rows, rebuy_rows, updated = get_rows(force=request.args.get("refresh") == "1")
    all_rows = rows + rebuy_rows
    return render_template(
        "index.html",
        rows=rows,
        rebuy_rows=rebuy_rows,
        updated=updated,
        total_weight=round(sum(r["weight"] for r in rows), 1),
        cash=CASH_WEIGHT,
        errors=[r["ticker"] for r in all_rows if r["error"]],
    )


@app.route("/api/prices")
def api_prices():
    rows, rebuy_rows, updated = get_rows(force=request.args.get("refresh") == "1")
    return jsonify({"updated": updated, "rows": rows, "rebuy": rebuy_rows})


if __name__ == "__main__":
    url = "http://127.0.0.1:5000"
    # Open the browser shortly after the server starts (debug=False, so no reloader double-open).
    threading.Timer(1.0, webbrowser.open, args=[url]).start()
    app.run(debug=False, port=5000)
