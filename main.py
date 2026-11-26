#!/usr/bin/env python3
"""Funniest Sign on a Haunted Server Room Door (cap 120).

Competition: u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a

Sign-off on the sign
--------------------
Draft one warned staff that a server whispering their name should
be logged as an incident, not a stand-up attendee. Workplace-true,
but the ghost never actually appears on the door.
Draft two asked visitors to enter quietly because a dead process
in Aisle 3 has waited since 2019 to be killed properly. The double
meaning charmed me; the sign still read more like a joke told
about the room than a notice taped to it.
The chosen sign is a flat prohibition with a haunting inside it:
do not reboot, because the ghost in Rack 4 finally learned the
admin password and will not share it again. Every sysadmin who has
been locked out at 3am feels that threat personally, and the
specific rack number makes the ghost a colleague, not a concept.
"""

import os
from pathlib import Path

DOOR_SIGN = (
    "DO NOT REBOOT: the ghost in Rack 4 finally learned the admin "
    "password and will not share it again."
)

SIGN_LIMIT = 120


def sign_fits(text: str) -> bool:
    # A door sign is read at a glance, so the check enforces the
    # glance: short, single-line, and nothing trailing off the edge.
    return 0 < len(text) <= SIGN_LIMIT and "\n" not in text


def post_sign() -> None:
    if not sign_fits(DOOR_SIGN):
        raise SystemExit("sign does not fit the door")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(DOOR_SIGN + "\n", encoding="utf-8")


if __name__ == "__main__":
    post_sign()

# Facilities note: Rack 4 was picked because every server room
# has one rack nobody wants to open after midnight.
