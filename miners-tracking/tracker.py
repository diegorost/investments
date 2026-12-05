"""
Price fetching for the miners tracker.

Uses the same Yahoo Finance chart endpoint as the miners-uplift Cloudflare Worker:
- current price = meta.regularMarketPrice
- 52-week ATH  = max of the daily highs over the last year
- % below ATH  = (ATH - current) / ATH * 100
- changes      = % change from a past daily close to the current price
"""

from concurrent.futures import ThreadPoolExecutor
from datetime import datetime

import requests

from companies import COMPANIES

YAHOO_CHART = "https://query1.finance.yahoo.com/v8/finance/chart/{symbol}?range=1y&interval=1d"
HEADERS = {"User-Agent": "Mozilla/5.0"}

# Tier thresholds from the newsletter (Tier Classification, page 2/21).
TIERS = [
    (20e9,  "Mega Cap"),
    (5e9,   "Senior"),
    (1e9,   "Mid-Tier"),
    (500e6, "Junior-Mid"),
    (100e6, "Junior"),
    (0,     "Micro"),
]

# Trading sessions back from today for each change period.
SESSIONS_BACK = {"today": 1, "5d": 5, "1m": 21, "3m": 63, "6m": 126}


def tier_for(market_cap):
    """Return the tier label for a market cap in USD, or None if unknown."""
    if market_cap is None:
        return None
    for minimum, label in TIERS:
        if market_cap >= minimum:
            return label
    return None


def tier_css_class(label):
    """Map a tier label (e.g. 'Junior-Mid Producer') to a badge CSS class."""
    if not label:
        return ""
    lowered = label.lower()
    # Check the more specific prefixes first ("junior-mid" before "junior").
    for prefix, css in [("mega", "mega-cap"), ("senior", "senior"), ("mid", "mid"),
                        ("junior-mid", "junior-mid"), ("junior", "junior"), ("micro", "micro")]:
        if lowered.startswith(prefix):
            return css
    return ""


def compute_changes(current, pairs):
    """
    Percent change from past closes to the current price.

    pairs: list of (timestamp, close) for daily bars, oldest first, closes not None.
    Returns {"today", "5d", "1m", "3m", "6m", "ytd", "1y"} -> float or None.
    """
    changes = {key: None for key in ("today", "5d", "1m", "3m", "6m", "ytd", "1y")}
    if current is None or not pairs:
        return changes

    def pct(base):
        return round((current - base) / base * 100, 2) if base else None

    for key, sessions in SESSIONS_BACK.items():
        # The last bar may be today's (partial) bar, so "today" compares with the previous one.
        if len(pairs) > sessions:
            changes[key] = pct(pairs[-1 - sessions][1])

    changes["1y"] = pct(pairs[0][1])

    # YTD: last close of the previous calendar year.
    current_year = datetime.fromtimestamp(pairs[-1][0]).year
    prev_year_closes = [close for ts, close in pairs if datetime.fromtimestamp(ts).year < current_year]
    if prev_year_closes:
        changes["ytd"] = pct(prev_year_closes[-1])

    return changes


def fetch_quote(symbol):
    """Return a dict with current, ath, changes and error. Values are None when the fetch fails."""
    empty = {"current": None, "ath": None, "changes": compute_changes(None, []), "error": None}
    try:
        r = requests.get(YAHOO_CHART.format(symbol=symbol), headers=HEADERS, timeout=15)
        r.raise_for_status()
        result = r.json()["chart"]["result"][0]
        current = result["meta"].get("regularMarketPrice")
        quote = result["indicators"]["quote"][0]
        highs = [h for h in (quote.get("high") or []) if h is not None]
        timestamps = result.get("timestamp") or []
        closes = quote.get("close") or []
        pairs = [(ts, c) for ts, c in zip(timestamps, closes) if c is not None]
        if current is None or not highs:
            empty["error"] = "no price data"
            return empty
        current = round(current, 2)
        return {
            "current": current,
            "ath": round(max(highs), 2),
            "changes": {k: (round(v, 2) if v is not None else None)
                        for k, v in compute_changes(current, pairs).items()},
            "error": None,
        }
    except Exception as exc:  # network errors, bad JSON, unknown symbol...
        empty["error"] = str(exc)[:120]
        return empty


def build_rows(companies=COMPANIES):
    """Fetch every company in parallel and return one dict per row, in list order."""
    with ThreadPoolExecutor(max_workers=8) as pool:
        quotes = list(pool.map(lambda c: fetch_quote(c["yahoo"]), companies))

    rows = []
    for rank, (company, quote) in enumerate(zip(companies, quotes), start=1):
        current, ath = quote["current"], quote["ath"]
        pct_below = round((ath - current) / ath * 100, 2) if current and ath else None
        label = company["tier"] or tier_for(company["market_cap"])
        rows.append({
            "rank": rank,
            "ticker": company["ticker"],
            "yahoo": company["yahoo"],
            "name": company["name"],
            "type": company["type"],
            "tier": label,
            "tier_class": tier_css_class(label),
            "current": current,
            "ath": ath,
            "pct_below": pct_below,
            "changes": quote["changes"],
            "weight": company["weight"],
            "rating": company["rating"],
            "error": quote["error"],
        })
    return rows
