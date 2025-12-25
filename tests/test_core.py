from aitemplate.core import summarize, triage_lines


def test_triage_finds_auth_fail() -> None:
    lines = ["SBC auth failed for user bob\n"]
    findings = triage_lines(lines)
    assert any(f.signal == "auth_fail" for f in findings)


def test_summarize_counts() -> None:
    lines = [
        "SBC auth failed\n",
        "UMG timeout waiting\n",
        "SoftX REGISTER received\n",
    ]
    findings = triage_lines(lines)
    counts = summarize(findings)
    assert counts["CRIT"] >= 1
    assert counts["WARN"] >= 1
    assert counts["INFO"] >= 1


def test_no_matches_returns_empty() -> None:
    findings = triage_lines(["hello world\n"])
    assert findings == []
