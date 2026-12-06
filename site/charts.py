#!/usr/bin/env python3
"""Draws one comparison chart per measure, from a data file, as static SVG.

usage: charts.py DATA.json OUTPUT_DIR
"""
from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path
from xml.sax.saxutils import escape

MAX_BYTES = 256 * 1024
MAX_MEASURES = 200
MAX_TEXT = 200
IDENT = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
WIDTH, LEFT, TRACK, BAR = 720, 110, 440, 22
NOT_MEASURED = "not measured"


class DataError(ValueError):
    pass


def _text(entry: dict, key: str) -> str:
    value = entry.get(key)
    if not isinstance(value, str) or not value.strip() or len(value) > MAX_TEXT:
        raise DataError(f"{key}: a text of 1 to {MAX_TEXT} characters is expected")
    return value.strip()


def _number(entry: dict, key: str) -> float | None:
    value = entry.get(key)
    if value is None:
        return None
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value <= 0:
        raise DataError(f"{key}: a positive finite number or null is expected")
    return float(value)


def measure(entry: object) -> dict:
    """Checks one measure of the data file and returns it with trimmed texts."""
    if not isinstance(entry, dict):
        raise DataError("a measure is an object")
    ident = _text(entry, "id")
    if not IDENT.fullmatch(ident):
        raise DataError(f"id: {ident[:40]!r} must be lowercase letters, digits and single hyphens")
    return {"id": ident, **{key: _text(entry, key) for key in ("name", "unit", "context", "evidence")},
            "before": _number(entry, "before"), "after": _number(entry, "after")}


def change(before: float | None, after: float | None) -> str:
    """Difference of the second value against the first, in percent, in words."""
    if before is None or after is None:
        return NOT_MEASURED
    percent = round((after - before) / before * 100)
    if percent == 0:
        return "no change"
    return f"{abs(percent)}% {'lower' if percent < 0 else 'higher'}"


def _amount(value: float) -> str:
    return f"{value:.1f}".rstrip("0").rstrip(".") if value < 100 else f"{value:.0f}"


def _bar(top: int, label: str, value: float | None, scale: float, unit: str, filled: bool) -> str:
    middle = top + BAR // 2 + 5
    row = f'<text x="{LEFT - 10}" y="{middle}" text-anchor="end">{escape(label)}</text>'
    if value is None:
        return row + f'<text x="{LEFT}" y="{middle}">{NOT_MEASURED}</text>'
    width = max(2, round(value / scale * TRACK))
    fill = "#000" if filled else "#fff"
    return (row + f'<rect x="{LEFT}" y="{top}" width="{width}" height="{BAR}" fill="{fill}" stroke="#000"/>'
            f'<text x="{LEFT + width + 8}" y="{middle}">{escape(_amount(value))} {escape(unit)}</text>')


def render(entry: dict, before_label: str, after_label: str) -> str:
    """One measure as a standalone SVG: two bars on one scale, values with their unit, and the difference."""
    scale = max(entry["before"] or 0.0, entry["after"] or 0.0) or 1.0
    difference = change(entry["before"], entry["after"])
    summary = f'{entry["name"]}: {before_label} against {after_label}, {difference}'
    return "".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} 150" width="{WIDTH}" height="150" role="img" '
        'font-family="sans-serif" font-size="14" fill="#000">',
        f"<title>{escape(summary)}</title><desc>{escape(entry['context'])}. {escape(entry['evidence'])}.</desc>",
        f'<rect width="{WIDTH}" height="150" fill="#fff"/>',
        f'<text x="10" y="24" font-size="16" font-weight="bold">{escape(entry["name"])}</text>',
        f'<text x="10" y="44" font-size="12">{escape(entry["context"])}. {escape(entry["evidence"])}.</text>',
        _bar(60, before_label, entry["before"], scale, entry["unit"], False),
        _bar(92, after_label, entry["after"], scale, entry["unit"], True),
        f'<text x="{LEFT}" y="138" font-size="12">{escape(difference)}</text>',
        "</svg>\n",
    ])


def charts(raw: str) -> dict[str, str]:
    """File name and SVG text of every measure of a data file."""
    try:
        data = json.loads(raw)
    except ValueError as error:
        raise DataError(f"not JSON: {error}") from error
    if not isinstance(data, dict) or not isinstance(data.get("measures"), list) or len(data["measures"]) > MAX_MEASURES:
        raise DataError(f"measures: a list of at most {MAX_MEASURES} measures is expected")
    before, after = _text(data, "before"), _text(data, "after")
    entries = [measure(entry) for entry in data["measures"]]
    if len({entry["id"] for entry in entries}) != len(entries):
        raise DataError("id: every measure needs its own")
    return {f'{entry["id"]}.svg': render(entry, before, after) for entry in entries}


def main(arguments: list[str]) -> int:
    if len(arguments) != 2:
        print(__doc__.strip().splitlines()[-1], file=sys.stderr)
        return 2
    source, out = Path(arguments[0]), Path(arguments[1])
    try:
        if source.stat().st_size > MAX_BYTES:
            raise DataError(f"larger than {MAX_BYTES} bytes")
        drawn = charts(source.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, DataError) as error:
        print(f"ERROR: {source.name}: {getattr(error, 'strerror', None) or error}", file=sys.stderr)
        return 1
    out.mkdir(parents=True, exist_ok=True)
    for name, svg in drawn.items():
        (out / name).write_text(svg, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
