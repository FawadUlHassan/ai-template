from __future__ import annotations

import logging

from fastapi import FastAPI
from pydantic import BaseModel

from aitemplate.core import summarize, triage_lines
from aitemplate.logging import setup_logging
from aitemplate.settings import settings

log = logging.getLogger("aitemplate.api")

app = FastAPI(title="AI Template API", version="0.1.0")


class TriageRequest(BaseModel):
    lines: list[str]


@app.on_event("startup")
def _startup() -> None:
    setup_logging(settings.log_level)
    log.info("api_startup")


@app.post("/triage")
def triage(req: TriageRequest) -> dict:
    findings = triage_lines(req.lines)
    return {
        "summary": summarize(findings),
        "findings": [f.__dict__ for f in findings],
    }
