from __future__ import annotations

from datetime import datetime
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
    """Last millisecond of the local day 'YYYY-MM-DD': 23:59:59.999 on the wall clock.

    The zone's offset at that instant applies, so DST days need no special case, and
    without a step into the next day 9999-12-31 cannot overflow.
    """
    return to_ms(parse_date(value, tz).replace(hour=23, minute=59, second=59,
                                               microsecond=999000))
