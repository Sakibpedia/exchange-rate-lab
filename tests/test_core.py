"""Tests for Exchange Rate Lab.

Copyright (c) 2026 S M Nazmuz Sakib <sakibpedia@gmail.com>
SPDX-License-Identifier: MIT
"""

from exchange_rate_lab.core import ai_insight, analyze

SAMPLE = {'domestic_price': 120, 'foreign_price': 100, 'spot': 1.1, 'domestic_rate': 4, 'foreign_rate': 2}


def test_analyze_returns_a_dictionary():
    result = analyze(SAMPLE)
    assert isinstance(result, dict)
    assert result


def test_insight_is_readable():
    result = analyze(SAMPLE)
    insight = ai_insight(result)
    assert "AI analyst" in insight
    assert len(insight) > 20
