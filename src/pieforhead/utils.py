from typing import TypedDict
from datetime import date, datetime, timezone


__version__ = "0.2.4"


class ExtraField(TypedDict):
    """Class used for type hinting extra fields."""

    id: int | None
    label: str | None
    text: str | None


def format_datetime(timestamp: str | datetime) -> str:
    """Get a datetime formatted as a string in the correct format."""

    # If it is already a string, just return it
    if isinstance(timestamp, str):
        return timestamp

    if timestamp.tzinfo is None or timestamp.utcoffset() is None:
        timestamp = timestamp.replace(tzinfo=timezone.utc)
    else:
        timestamp = timestamp.astimezone(timezone.utc)

    return timestamp.isoformat(timespec="microseconds").replace("+00:00", "Z")


def datetime_in_past(timestamp: datetime) -> bool:
    """Return True if the given datetime is in the past."""
    if timestamp.tzinfo is None or timestamp.utcoffset() is None:
        timestamp = timestamp.replace(tzinfo=timezone.utc)
    else:
        timestamp = timestamp.astimezone(timezone.utc)

    return timestamp < datetime.now(timezone.utc)


def format_date(timestamp: str | date) -> str:
    """Get a date formatted as a YYYY-MM-DD string."""
    if isinstance(timestamp, str):
        return timestamp

    return timestamp.strftime("%Y-%m-%d")


def date_in_past(timestamp: date) -> bool:
    """Return True if the given date is in the past."""
    return timestamp < date.today()
