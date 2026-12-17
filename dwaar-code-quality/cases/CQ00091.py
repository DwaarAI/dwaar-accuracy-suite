from dataclasses import dataclass


@dataclass
class Version:
    major: int
    minor: int


def is_compatible(current: Version, required: Version) -> bool:
    return current.major == required.major and current.minor >= required.minor
