#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Write refreshed WorkBuddy tokens back to the GitHub Actions secret (for public repos)."""
import json
import os
import subprocess
import sys


def main():
    try:
        with open("wb_refresh_tokens.json", encoding="utf-8") as f:
            d = json.load(f)
    except Exception as e:
        print("无可写回状态:", e)
        return 0
    lines = sorted(
        "%s:%s:%s" % (u, (e or {}).get("access_token") or "", (e or {}).get("refresh_token") or "")
        for u, e in d.items() if isinstance(e, dict) and e.get("refresh_token")
    )
    if not lines:
        print("状态为空，跳过写回 Secret")
        return 0
    cur = sorted(x.strip() for x in (os.environ.get("WORKBUDDY_REFRESH_TOKEN") or "").splitlines() if x.strip())
    if lines == cur:
        print("令牌未变化，跳过写回 Secret")
        return 0
    repo = os.environ.get("GITHUB_REPOSITORY", "powerwowowowo/WorkBuddy-Daily")
    val = "\n".join(lines)
    r = subprocess.run(["gh", "secret", "set", "WORKBUDDY_REFRESH_TOKEN", "--repo", repo],
                       input=val.encode("utf-8"))
    print("写回 Secret:", "成功" if r.returncode == 0 else "失败")
    return 0


if __name__ == "__main__":
    sys.exit(main())
