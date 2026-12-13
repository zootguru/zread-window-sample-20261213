"""Group orchard sensor readings into fixed time intervals."""

WINDOW_MINUTES = 37


def window_start(minute):
    """Return the inclusive start of the interval containing this minute."""
    if minute < 0:
        raise ValueError("minute must be nonnegative")
    return (minute // WINDOW_MINUTES) * WINDOW_MINUTES
