"""Exercise only. A trusted adapter must validate real signatures and scanner output."""

from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Evidence:
    digest: str
    scanned_digest: str
    trusted_builder: bool
    scan_complete: bool
    credential_detected: bool
    critical: int


def review(e):
    if not e.digest or e.digest != e.scanned_digest:
        return "HOLD: digest"
    if e.trusted_builder is not True:
        return "HOLD: provenance"
    if e.scan_complete is not True:
        return "HOLD: missing report"
    if e.credential_detected is not False:
        return "HOLD: credential"
    if type(e.critical) is not int or e.critical < 0:
        return "HOLD: invalid count"
    if e.critical:
        return "HOLD: critical findings"
    return "ELIGIBLE"


EXAMPLE = Evidence("demo-A", "demo-A", True, True, False, 0)
if __name__ == "__main__":
    for change in [
        {},
        {"scanned_digest": "demo-B"},
        {"trusted_builder": False},
        {"scan_complete": False},
        {"credential_detected": True},
        {"critical": 1},
    ]:
        print(change, review(replace(EXAMPLE, **change)))
