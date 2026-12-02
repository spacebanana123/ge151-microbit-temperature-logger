"""A fake `log` module for testing on your laptop. Rows are kept in a list."""

MILLISECONDS = 1
SECONDS = 10
MINUTES = 600
HOURS = 36000
DAYS = 864000

rows: list[dict[str, object]] = []
_labels: tuple[str, ...] = ()


def set_labels(*labels: str, timestamp: int | None = None) -> None:
    global _labels
    _labels = labels


def add(data: dict[str, object] | None = None, **kwargs: object) -> None:
    row = dict(data or {})
    row.update(kwargs)
    rows.append(row)


def delete(full: bool = False) -> None:
    rows.clear()


def set_mirroring(serial: bool) -> None:
    pass
