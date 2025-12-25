from __future__ import annotations

import argparse
import logging
from pathlib import Path

from aitemplate.artifacts import write_csv, write_json
from aitemplate.core import summarize, triage_lines
from aitemplate.logging import setup_logging
from aitemplate.settings import settings

log = logging.getLogger("aitemplate.cli")


def main() -> int:
    p = argparse.ArgumentParser(description="AI Template CLI: log triage")
    p.add_argument("file", type=Path, help="Path to log file")
    args = p.parse_args()

    setup_logging(settings.log_level)

    if not args.file.exists():
        log.error("file_not_found", extra={"path": str(args.file)})
        raise SystemExit(2)

    lines = args.file.read_text(encoding="utf-8", errors="replace").splitlines(True)
    findings = triage_lines(lines)
    counts = summarize(findings)

    out_json = write_json(findings, settings.artifact_dir)
    out_csv = write_csv(findings, settings.artifact_dir)

    log.info("triage_done")
    print("Summary:", counts)
    print("Artifacts:", out_json, out_csv)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
