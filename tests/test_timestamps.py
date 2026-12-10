from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

from pland_cli.utils.timestamps import end_of_day_ms, from_ms, parse_date, to_ms

BERLIN = ZoneInfo("Europe/Berlin")
EPOCH = datetime(1970, 1, 1, tzinfo=timezone.utc)


def _ms(iso: str) -> int:
    return (datetime.fromisoformat(iso) - EPOCH) // timedelta(milliseconds=1)


def test_end_of_day_dst_short_day():
    # 2026-03-29 has 23 hours in Berlin; a fixed 24 h would reach into the next day.
    assert end_of_day_ms("2026-03-29") == _ms("2026-03-29T23:59:59.999+02:00")


def test_end_of_day_dst_long_day():
    # 2026-10-25 has 25 hours; a fixed 24 h would drop its last hour.
    assert end_of_day_ms("2026-10-25") == _ms("2026-10-25T23:59:59.999+01:00")


def test_roundtrip_ms():
    dt = datetime(2024, 4, 15, 8, 0, tzinfo=BERLIN)
    assert from_ms(to_ms(dt)) == dt


def test_to_ms_is_milliseconds():
    dt = datetime(1970, 1, 1, 0, 0, 1, tzinfo=ZoneInfo("UTC"))
    assert to_ms(dt) == 1000


def test_parse_date_returns_berlin_midnight():
    dt = parse_date("2024-04-15")
    assert (dt.year, dt.month, dt.day) == (2024, 4, 15)
    assert dt.tzinfo is not None


def test_end_of_day_last_representable_day():
    # Stepping to the next midnight would overflow past year 9999.
    assert end_of_day_ms("9999-12-31") == _ms("9999-12-31T23:59:59.999+01:00")
