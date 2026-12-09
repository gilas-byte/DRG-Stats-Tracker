"""Read DRG saves without modifying them, rejecting observed concurrent writes."""
import os
import time
from pathlib import Path


class UnstableSaveError(OSError):
    """The save changed while it was being read."""


def _signature(stat):
    return (stat.st_dev, stat.st_ino, stat.st_size, stat.st_mtime_ns, stat.st_ctime_ns)


def read_stable_save(path, *, attempts=3, retry_delay=0.15):
    """Return bytes from an apparently stable file, or raise an I/O error.

    Metadata checks are best-effort, not a guarantee of an atomic game save.
    The parser remains responsible for validating the binary format.
    """
    if attempts < 1 or retry_delay < 0:
        raise ValueError("Invalid retry policy")
    path = Path(path)
    for attempt in range(attempts):
        try:
            with path.open("rb") as stream:
                before = os.fstat(stream.fileno())
                data = stream.read()
                after = os.fstat(stream.fileno())
            current = path.stat()
            if (_signature(before) != _signature(after)
                    or _signature(after) != _signature(current)
                    or len(data) != after.st_size):
                raise UnstableSaveError("Save changed during read")
            return data
        except OSError:
            if attempt + 1 == attempts:
                raise
            time.sleep(retry_delay)
