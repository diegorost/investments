"""
Model portfolio from The Daily Gold Premium #1015 (29 Nov 2026), page 2.

Fields:
    name        Company name
    ticker      Ticker as shown in the newsletter (OTC / US listing)
    yahoo       Symbol used on Yahoo Finance (TSX, ASX, NYSE American...)
    type        Producer / Developer / Explorer ...
    weight      % of the portfolio (from the newsletter)
    rating      Hold / Buy (from the newsletter)
    tier        Tier label as in miners-uplift (manual). None = derive from market_cap.
    market_cap  Market cap in USD (from the Top10 section). None = not in newsletter.
"""

PORTFOLIO_ISSUE = "TDG #1015 - 29 Nov 2026"

COMPANIES = [
    {"name": "Liberty Gold",          "ticker": "LGDTF",  "yahoo": "LGD.TO",  "type": "Developer",    "weight": 13.6, "rating": "Hold", "tier": None,                   "market_cap": 723e6},
    {"name": "AbraSilver Resource",   "ticker": "ABRRF",  "yahoo": "ABRA.TO", "type": "Developer",    "weight": 10.3, "rating": "Hold", "tier": "Junior Dev",           "market_cap": None},
    {"name": "G Mining Ventures",     "ticker": "GMINF",  "yahoo": "GMIN.TO", "type": "Producer",     "weight": 8.7,  "rating": "Hold", "tier": "Junior-Mid Producer",  "market_cap": 9.75e9},
    {"name": "Rio2",                  "ticker": "RIOFF",  "yahoo": "RIO.TO",  "type": "Producer",     "weight": 8.5,  "rating": "Hold", "tier": "Junior Dev",           "market_cap": 954e6},
    {"name": "GoGold Resources",      "ticker": "GLGDF",  "yahoo": "GGD.TO",  "type": "Prod/Dev",     "weight": 8.2,  "rating": "Hold", "tier": "Junior-Mid Producer",  "market_cap": 989e6},
    {"name": "Unico Silver",          "ticker": "USLRF",  "yahoo": "USL.AX",  "type": "Developer",    "weight": 7.3,  "rating": "Hold", "tier": None,                   "market_cap": 228e6},
    {"name": "Equinox Gold",          "ticker": "EQX",    "yahoo": "EQX",     "type": "Producer",     "weight": 6.3,  "rating": "Hold", "tier": "Mid-Tier Producer",    "market_cap": 11.75e9},
    {"name": "K92 Mining",            "ticker": "KNTNF",  "yahoo": "KNT.TO",  "type": "Producer",     "weight": 5.8,  "rating": "Hold", "tier": "Junior-Mid Producer",  "market_cap": None},
    {"name": "Aris Mining",           "ticker": "ARIS",   "yahoo": "ARIS.TO", "type": "Producer",     "weight": 5.5,  "rating": "Hold", "tier": "Junior-Mid Producer",  "market_cap": None},
    {"name": "Montage Gold",          "ticker": "MAUTF",  "yahoo": "MAU.TO",  "type": "Developer",    "weight": 5.2,  "rating": "Hold", "tier": "Junior Dev",           "market_cap": None},
    {"name": "Andean Silver",         "ticker": "ADSLF",  "yahoo": "ASL.AX",  "type": "Developer",    "weight": 4.6,  "rating": "Hold", "tier": "Junior Explorer",      "market_cap": 214e6},
    {"name": "Dakota Gold",           "ticker": "DC",     "yahoo": "DC",      "type": "Explorer/Dev", "weight": 4.6,  "rating": "Buy",  "tier": "Junior Dev",           "market_cap": 540e6},
]

# Cash position in the newsletter (%).
CASH_WEIGHT = 10.4

# Companies the newsletter says it intends to re-buy ("I intend to re-buy Snowline Gold
# and New Pacific Metals"). Not in the portfolio yet, so no weight.
REBUY = [
    {"name": "Snowline Gold",         "ticker": "SNWGF",  "yahoo": "SGD.TO",  "type": "Explorer/Dev", "weight": None, "rating": "Re-buy", "tier": "Junior Explorer", "market_cap": 1.65e9},
    {"name": "New Pacific Metals",    "ticker": "NEWP",   "yahoo": "NEWP",    "type": "Developer",    "weight": None, "rating": "Re-buy", "tier": "Junior Dev",      "market_cap": 877e6},
]
