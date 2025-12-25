from __future__ import annotations

import random
import re
from collections.abc import Iterable
from dataclasses import dataclass

random.seed(42)  # simple reproducibility baseline


@dataclass(frozen=True)
class Finding:
    severity: str
    signal: str
    line: str


PATTERNS: list[tuple[str, str, re.Pattern[str]]] = [
    ("CRIT", "auth_fail", re.compile(r"(auth|authentication).*(fail|denied)", re.I)),
    ("CRIT", "sip_5xx", re.compile(r"\bSIP\b.*\b(5\d\d)\b", re.I)),
    ("WARN", "timeout", re.compile(r"(timeout|timed out)", re.I)),
    ("WARN", "retransmit", re.compile(r"(retransmit|retransmission)", re.I)),
    ("INFO", "register", re.compile(r"\bREGISTER\b", re.I)),
]


def triage_lines(lines: Iterable[str]) -> list[Finding]:
    out: list[Finding] = []
    for line in lines:
        s = line.rstrip("\n")
        for sev, sig, rx in PATTERNS:
            if rx.search(s):
                out.append(Finding(severity=sev, signal=sig, line=s))
    return out


def summarize(findings: list[Finding]) -> dict[str, int]:
    counts: dict[str, int] = {"CRIT": 0, "WARN": 0, "INFO": 0}
    for f in findings:
        counts[f.severity] = counts.get(f.severity, 0) + 1
    return counts
