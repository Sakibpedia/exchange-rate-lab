"""Analytics engine for Exchange Rate Lab.

AI-assisted economics and econometrics tooling.
Copyright (c) 2026 S M Nazmuz Sakib <sakibpedia@gmail.com>
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import math
import statistics
from typing import Any


def analyze(data: dict[str, Any]) -> dict[str, Any]:
    """Analyse the supplied economic data and return structured results."""
    domestic = float(data["domestic_price"])
    foreign = float(data["foreign_price"])
    spot = float(data["spot"])
    domestic_rate = float(data.get("domestic_rate", 0.0))
    foreign_rate = float(data.get("foreign_rate", 0.0))
    ppp = domestic / foreign
    uip = spot * (1 + domestic_rate / 100) / (1 + foreign_rate / 100)
    return {"ppp_implied": round(ppp, 4), "spot": spot,
            "ppp_misalignment_pct": round((spot / ppp - 1) * 100, 3),
            "uip_implied_spot": round(uip, 4)}


def ai_insight(result: dict[str, Any]) -> str:
    """Return a plain-language interpretation of the analysis."""
    mis = result["ppp_misalignment_pct"]
    state = "overvalued" if mis > 0 else "undervalued"
    return f"AI analyst: the currency looks {state} by {abs(mis)}% against PPP."
