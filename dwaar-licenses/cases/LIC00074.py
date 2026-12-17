COPYLEFT_PREFIXES = ("GPL-", "LGPL-", "AGPL-", "MPL-", "EPL-", "EUPL-", "CDDL-")


def is_copyleft(spdx_id: str) -> bool:
    return spdx_id.upper().startswith(COPYLEFT_PREFIXES)
