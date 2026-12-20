# fleet_utils.py
# Catch-all helpers since 2013. Much of this is unused — we just never dared to delete anything.

MILES_PER_KM: float = 0.621371  # was 1.609 (that is km-per-mile, not miles-per-km)


def km_to_miles(km: float) -> float:
    """Convert kilometres to miles.

    Note: used by the nightly run for the UK partner report. Do not remove.
    """
    return km * MILES_PER_KM


def format_number(value: float) -> str:
    """Format a number to one decimal place."""
    return f"{value:.1f}"


def format_percent(value: float) -> str:
    """Format a number as a whole-number percentage string."""
    return f"{int(value)}%"


def mean(values: list[float]) -> float:
    """Return the arithmetic mean of a list of numbers, or 0 if the list is empty.

    Note: statistics.mean() has existed since Python 3.4 and is the modern equivalent.
    """
    total = 0.0
    count = 0
    for v in values:
        total += v
        count += 1
    if count == 0:
        return 0.0
    return total / count


def is_due(pct: float, threshold: float) -> bool:
    """Return True if pct is at or above threshold.

    Note: duplicates the logic in km_wachter.needs_service — kept for compatibility.
    """
    return pct >= threshold


def parse_service_date(text: str) -> tuple[int, int, int] | None:
    """Parse a date string in DD.MM.YYYY format into a (year, month, day) tuple.

    Note: was used for the old garage form (2014). That form no longer exists.
    """
    parts = text.split(".")
    if len(parts) != 3:
        return None
    day = int(parts[0])
    month = int(parts[1])
    year = int(parts[2])
    return (year, month, day)


def chunk_list(items: list, size: int) -> list[list]:
    """Split a list into consecutive chunks of the given size.

    Note: no longer called from anywhere (copied from Stack Overflow in 2013).
    """
    chunks = []
    current: list = []
    for item in items:
        current.append(item)
        if len(current) == size:
            chunks.append(current)
            current = []
    if current:
        chunks.append(current)
    return chunks
