from __future__ import annotations

from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

BERLIN = ZoneInfo("Europe/Berlin")


def to_ms(dt: datetime) -> int:
    """datetime → Unix-Millisekunden."""
    return int(dt.timestamp() * 1000)


def from_ms(ms: int, tz: ZoneInfo = BERLIN) -> datetime:
    """Unix-Millisekunden → datetime (Default Europe/Berlin)."""
    return datetime.fromtimestamp(ms / 1000, tz=tz)


def parse_date(value: str, tz: ZoneInfo = BERLIN) -> datetime:
    """ISO-Datum 'YYYY-MM-DD' → Mitternacht in der Ziel-Zeitzone."""
    d = datetime.strptime(value, "%Y-%m-%d")
    return d.replace(tzinfo=tz)


def end_of_day_ms(value: str, tz: ZoneInfo = BERLIN) -> int:
    """Last millisecond of the local day 'YYYY-MM-DD': next local midnight minus 1 ms.

    Aware-datetime arithmetic is wall-clock, so the day has 23 or 25 hours on DST changes.
    """
    return to_ms(parse_date(value, tz) + timedelta(days=1)) - 1
