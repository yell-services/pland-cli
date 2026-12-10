"""Click types the generated commands use for timestamps and sort orders."""
from __future__ import annotations

import json
import re
from datetime import datetime
from typing import Any

import click

from pland_cli.utils.timestamps import BERLIN, end_of_day_ms, parse_date, to_ms

_DIRECTIONS = {"asc": 1, "desc": -1}


class Timestamp(click.ParamType):
    """Epoch ms, YYYY-MM-DD or an ISO datetime → epoch ms; naive values are Europe/Berlin.

    A bare date is the start of the day, or its last millisecond for an upper bound.
    """

    name = "timestamp"

    def __init__(self, upper: bool = False) -> None:
        self.upper = upper

    def convert(self, value: Any, param: click.Parameter | None,
                ctx: click.Context | None) -> int:
        if isinstance(value, int):
            return value
        text = str(value).strip()
        # Out of range (year 10000, more digits than int() parses) is a usage error too.
        try:
            if re.fullmatch(r"[0-9]+", text):
                return int(text)
            try:
                return end_of_day_ms(text) if self.upper else to_ms(parse_date(text))
            except ValueError:
                pass
            dt = datetime.fromisoformat(text)
            return to_ms(dt if dt.tzinfo else dt.replace(tzinfo=BERLIN))
        except (ValueError, OverflowError):
            self.fail(f"{value!r} is not a valid point in time. Use epoch ms, YYYY-MM-DD or "
                      "ISO datetime (e.g. 2026-12-01T08:00, naive = Europe/Berlin).", param, ctx)


class Sort(click.ParamType):
    """field, -field or field:asc|desc → the JSON sort object the API wants; JSON passes through."""

    name = "sort"

    def convert(self, value: Any, param: click.Parameter | None,
                ctx: click.Context | None) -> str:
        text = str(value).strip()
        if text.startswith("{"):
            try:
                json.loads(text)
            except json.JSONDecodeError as e:
                self.fail(f"{value!r} is not valid JSON: {e}", param, ctx)
            return value
        field, colon, order = text.partition(":")
        if colon:
            direction = _DIRECTIONS.get(order.lower())
        else:
            direction = -1 if field.startswith("-") else 1
            field = field.removeprefix("-")
        if not field or direction is None:
            self.fail(f"{value!r} is not a sort order. Use field, -field, field:asc, "
                      'field:desc or JSON {"by": "field", "direction": 1}.', param, ctx)
        return json.dumps({"by": field, "direction": direction})
