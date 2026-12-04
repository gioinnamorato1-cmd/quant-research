"""Pre-registration: fingerprint a hypothesis spec before any test is run.

Usage:
    python -m validation.preregister specs/H123.md

Appends the SHA-256 hash and UTC timestamp to `registry.csv`. If the spec is
edited later, its hash no longer matches the registry entry.
"""
import csv
import hashlib
import sys
from datetime import datetime, timezone
from pathlib import Path

REGISTRY = Path("registry.csv")


def fingerprint(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def register(path, registry=REGISTRY):
    digest = fingerprint(path)
    stamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    new = not Path(registry).exists()
    with open(registry, "a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["timestamp_utc", "spec", "sha256"])
        w.writerow([stamp, str(path), digest])
    return digest


def verify(path, registry=REGISTRY):
    """True if the spec's current hash matches a registered entry."""
    digest = fingerprint(path)
    with open(registry) as f:
        return any(row["sha256"] == digest for row in csv.DictReader(f))


if __name__ == "__main__":
    for spec in sys.argv[1:]:
        print(spec, register(spec))
