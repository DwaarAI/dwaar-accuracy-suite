BANNED = ("GPL-3.0-only", "AGPL-3.0-only")


def check(header: str) -> str | None:
    for b in BANNED:
        if b in header:
            return "files in this repo must not be licensed " + b
    return None
