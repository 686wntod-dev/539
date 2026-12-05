#!/usr/bin/env python3
"""Capture the official CTBC Taiwan Lottery results page as raw evidence.

Manual post-draw rerun trigger; do not promote captured data without a separate reconciliation.
# Daily schedule covers the two Sunday draws explicitly listed in Stage292 calendar v2.

This is a source-probe only. It never writes to or promotes the project master.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path

import requests

URL = "https://lotto.ctbcbank.com/result_all.htm"

class VisibleText(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
    def handle_data(self, data):
        if data and data.strip():
            self.parts.append(data.strip())

def decode_html_bytes(raw: bytes, response_encoding: str | None = None, apparent_encoding: str | None = None):
    # BOM takes precedence over a possibly incorrect HTTP/meta charset declaration.
    if raw.startswith(b"\xef\xbb\xbf"):
        return raw.decode("utf-8-sig"), "utf-8-sig"
    meta = re.search(rb"<meta[^>]+charset\s*=\s*[\"']?([a-zA-Z0-9._-]+)", raw[:8192], re.I)
    candidates = []
    if meta:
        candidates.append(meta.group(1).decode("ascii", errors="ignore"))
    candidates.extend([apparent_encoding, response_encoding, "utf-8", "big5", "cp950"])
    seen = set()
    for encoding in candidates:
        if not encoding or encoding.lower() in seen:
            continue
        seen.add(encoding.lower())
        try:
            return raw.decode(encoding, errors="strict"), encoding
        except (LookupError, UnicodeDecodeError):
            continue
    fallback = response_encoding or apparent_encoding or "utf-8"
    return raw.decode(fallback, errors="replace"), fallback

def parse_539_record(html_text: str):
    parser = VisibleText()
    parser.feed(html_text)
    text = re.sub(r"\s+", " ", " ".join(parser.parts))
    pattern = re.compile(
        r"遊\s*戲\s*今彩539.*?"
        r"期\s*別\s*第\s*(\d+)\s*期.*?"
        r"開獎日期\s*民國\s*(\d+)\s*年\s*(\d+)\s*月\s*(\d+)\s*日.*?"
        r"依大小順序排列\s*[:：]?\s*"
        r"(\d{2})\s+(\d{2})\s+(\d{2})\s+(\d{2})\s+(\d{2})",
        re.S,
    )
    m = pattern.search(text)
    if not m:
        raise ValueError("Could not parse the 今彩539 section from the official result page")
    issue, roc_year, month, day, *numbers = m.groups()
    nums = [int(x) for x in numbers]
    if len(set(nums)) != 5 or any(n < 1 or n > 39 for n in nums):
        raise ValueError(f"Parsed invalid five-number record: {nums}")
    year = int(roc_year) + 1911
    return {
        "game": "今彩539",
        "official_issue_id": issue,
        "draw_date": f"{year:04d}-{int(month):02d}-{int(day):02d}",
        "numbers_sorted": nums,
        "source_url": URL,
        "source_class": "OFFICIAL_PRIMARY_RESULT_PAGE_HTML",
        "promotion_status": "APPEND_CANDIDATE_ONLY_NOT_PROMOTED",
    }

def capture(out_dir: Path, expected_date: str | None = None, expected_issue: str | None = None):
    out_dir.mkdir(parents=True, exist_ok=True)
    fetched = datetime.now(timezone.utc).isoformat()
    response = requests.get(
        URL,
        headers={
            "User-Agent": "Mozilla/5.0 (compatible; 539EvidenceProbe/1.0)",
            "Accept": "text/html,application/xhtml+xml",
            "Accept-Language": "zh-TW,zh;q=0.9,en;q=0.5",
            "Cache-Control": "no-cache",
        },
        timeout=(10, 30),
    )
    raw = response.content
    raw_path = out_dir / "ctbc_result_all.raw.html"
    raw_path.write_bytes(raw)
    digest = hashlib.sha256(raw).hexdigest()
    html_text, encoding = decode_html_bytes(raw, response.encoding, response.apparent_encoding)
    meta = {
        "source_url": URL,
        "fetched_at_utc": fetched,
        "http_status": response.status_code,
        "response_headers": {
            k: v for k, v in response.headers.items()
            if k.lower() not in {"set-cookie", "authorization"}
        },
        "encoding_used": encoding,
        "raw_bytes": len(raw),
        "raw_sha256": digest,
        "raw_file": raw_path.name,
        "source_class": "OFFICIAL_PRIMARY_RESULT_PAGE_HTML",
        "promotion_status": "APPEND_CANDIDATE_ONLY_NOT_PROMOTED",
    }
    if response.status_code != 200:
        meta["status"] = "BLOCKED_HTTP_STATUS"
        meta["parse_error"] = f"HTTP {response.status_code}"
        (out_dir / "probe_metadata.json").write_text(
            json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        return 2
    try:
        record = parse_539_record(html_text)
        meta["record"] = record
        if expected_date and record["draw_date"] != expected_date:
            raise ValueError(f"Expected date {expected_date}, received {record['draw_date']}")
        if expected_issue and record["official_issue_id"] != expected_issue:
            raise ValueError(f"Expected issue {expected_issue}, received {record['official_issue_id']}")
        meta["status"] = "PASS_OFFICIAL_PAGE_CAPTURE_AND_PARSE"
    except Exception as exc:
        meta["status"] = "CAPTURED_PARSE_OR_EXPECTATION_FAILURE"
        meta["parse_error"] = str(exc)
        (out_dir / "probe_metadata.json").write_text(
            json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        return 3
    (out_dir / "probe_metadata.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return 0

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="ctbc_probe")
    ap.add_argument("--expected-date")
    ap.add_argument("--expected-issue")
    args = ap.parse_args()
    code = capture(Path(args.out), args.expected_date, args.expected_issue)
    print((Path(args.out) / "probe_metadata.json").read_text(encoding="utf-8"))
    return code

if __name__ == "__main__":
    sys.exit(main())
