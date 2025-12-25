from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path

import pandas as pd

from aitemplate.core import Finding


def ensure_dir(path: str) -> Path:
    p = Path(path)
    p.mkdir(parents=True, exist_ok=True)
    return p


def write_json(findings: list[Finding], out_dir: str, name: str = "findings.json") -> Path:
    d = ensure_dir(out_dir) / name
    payload = [asdict(f) for f in findings]
    d.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    return d


def write_csv(findings: list[Finding], out_dir: str, name: str = "findings.csv") -> Path:
    d = ensure_dir(out_dir) / name
    df = pd.DataFrame([asdict(f) for f in findings])
    df.to_csv(d, index=False)
    return d
