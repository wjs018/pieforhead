from datetime import date, datetime, timezone, timedelta

from pieforhead.utils import date_in_past, datetime_in_past, format_date, format_datetime


def test_format_date_preserves_string():
    assert format_date("2025-06-07") == "2025-06-07"


def test_format_date_returns_yyyy_mm_dd():
    assert format_date(date(2025, 6, 7)) == "2025-06-07"


def test_date_in_past_with_past_date():
    assert date_in_past(date(2000, 1, 1)) is True


def test_date_in_past_with_future_date():
    assert date_in_past(date(2999, 1, 1)) is False


def test_format_datetime_preserves_string():
    assert format_datetime("2025-06-07T02:29:07Z") == "2025-06-07T02:29:07Z"


def test_format_datetime_interprets_naive_datetime_as_utc():
    timestamp = datetime(2025, 6, 7, 2, 29, 7, 980084)

    assert format_datetime(timestamp) == "2025-06-07T02:29:07.980084Z"


def test_format_datetime_converts_aware_datetime_to_utc():
    timestamp = datetime(
        2025,
        6,
        7,
        4,
        29,
        7,
        tzinfo=timezone(timedelta(hours=2)),
    )

    assert format_datetime(timestamp) == "2025-06-07T02:29:07.000000Z"


def test_datetime_in_past_with_naive_datetime():
    timestamp = datetime(2000, 1, 1)

    assert datetime_in_past(timestamp) is True


def test_datetime_in_future_with_naive_datetime():
    timestamp = datetime(2999, 1, 1)

    assert datetime_in_past(timestamp) is False


def test_datetime_in_past_with_aware_datetime():
    timestamp = datetime.now(timezone(timedelta(hours=-5))) - timedelta(hours=1)

    assert datetime_in_past(timestamp) is True
