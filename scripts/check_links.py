#!/usr/bin/env python3
"""Check paper and repository links without downloading full documents."""

from __future__ import annotations

import concurrent.futures
import datetime as dt
import json
from pathlib import Path

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "data" / "works.json"
OUTPUT = ROOT / "data" / "link-check.json"
USER_AGENT = "Mozilla/5.0 (compatible; VLMKnowledgeBaseLinkCheck/1.0)"


def check(url: str) -> tuple[str, dict]:
    try:
        session = requests.Session()
        session.mount(
            "https://",
            HTTPAdapter(max_retries=Retry(total=2, connect=2, read=2, backoff_factor=0.5)),
        )
        response = session.head(
            url,
            allow_redirects=True,
            timeout=20,
            headers={"User-Agent": USER_AGENT, "Accept": "text/html,application/pdf,*/*"},
        )
        if response.status_code in {400, 405} or response.status_code >= 500:
            response = session.get(
                url,
                allow_redirects=True,
                timeout=25,
                stream=True,
                headers={"User-Agent": USER_AGENT, "Range": "bytes=0-1023"},
            )
        status = response.status_code
        login_redirect = url.startswith("https://doi.org/") and any(
            host in response.url for host in ("sso.apa.org", "login.", "/oauth/")
        )
        state = "ok" if status < 400 else "blocked" if status in {401, 403, 418, 429} or login_redirect else "failed"
        return url, {
            "state": state,
            "status": status,
            "final_url": response.url,
            "checked_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        }
    except requests.RequestException as exc:
        return url, {
            "state": "error",
            "error": f"{type(exc).__name__}: {exc}",
            "checked_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        }


def main() -> None:
    works = json.loads(CATALOG.read_text(encoding="utf-8"))["works"]
    urls = sorted({work["paper_url"] for work in works} | {work["code_url"] for work in works if work.get("code_url")})
    results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        futures = {pool.submit(check, url): url for url in urls}
        for index, future in enumerate(concurrent.futures.as_completed(futures), start=1):
            url, result = future.result()
            results[url] = result
            if index % 25 == 0 or index == len(urls):
                print(f"checked {index}/{len(urls)}")
    counts = {}
    for result in results.values():
        counts[result["state"]] = counts.get(result["state"], 0) + 1
    payload = {
        "checked_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "counts": counts,
        "results": dict(sorted(results.items())),
    }
    OUTPUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(counts, ensure_ascii=False))


if __name__ == "__main__":
    main()
