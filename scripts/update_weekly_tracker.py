#!/usr/bin/env python3
"""Updates the JAII Platform Master Tracker Epic (#4) in jaii-plat/jaii-planning across all 5 repos."""

import argparse
import datetime
import json
import os
import urllib.request
from concurrent.futures import ThreadPoolExecutor

ORG = "jaii-plat"
REPOS = [
    "jaii-backend",
    "jaii-frontend",
    "jaii-customer-app",
    "jaii-laundry-app",
    "jaii-driver-app",
]

TEAM_ROLES = {
    "syadmostafa-essam": "Backend Lead",
    "Yousef-Ashraf-Syadtech": "Payment Gateway & Full-Stack",
    "SaifGodah-Syad": "Payment Gateway & Support",
    "YasmeenKhalid23": "Admin Frontend Lead",
    "ahmed-syad": "Mobile Flutter Lead",
    "rawanmaher-syad": "Mobile UI/UX (Figma)",
    "Ahmedkhalid1902": "Admin UI/UX (Figma)",
    "mohamedredafawzy": "QA / QC Lead",
}

START_MARKER = "<!-- weekly-tracker:start -->"
END_MARKER = "<!-- weekly-tracker:end -->"


def get_token():
    for var in ("JAII_TRACKER_TOKEN", "GH_TOKEN", "GITHUB_TOKEN"):
        val = os.environ.get(var, "").strip()
        if val:
            return val
    raise RuntimeError("No GitHub token found in JAII_TRACKER_TOKEN, GH_TOKEN, or GITHUB_TOKEN")


def gh_req(method, url, token, payload=None):
    headers = {
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github+json",
        "User-Agent": "jaii-weekly-tracker",
        "Content-Type": "application/json",
    }
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(req) as resp:
        raw = resp.read().decode("utf-8")
        return json.loads(raw) if raw else {}


def fetch_repo_snapshot(repo, token):
    open_issues = []
    page = 1
    while True:
        batch = gh_req(
            "GET",
            f"https://api.github.com/repos/{ORG}/{repo}/issues?state=open&per_page=100&page={page}",
            token,
        )
        if not batch:
            break
        open_issues.extend([i for i in batch if "pull_request" not in i])
        if len(batch) < 100:
            break
        page += 1
    prs = gh_req("GET", f"https://api.github.com/repos/{ORG}/{repo}/pulls?state=open&per_page=30", token)
    commits = gh_req("GET", f"https://api.github.com/repos/{ORG}/{repo}/commits?per_page=1", token)
    top_commit = commits[0] if commits else None
    return {
        "repo": repo,
        "open_issues": open_issues,
        "open_prs": prs,
        "latest_commit": top_commit,
    }


def classify_priority(issue_title):
    t = issue_title.lower()
    if any(
        k in t
        for k in [
            "pgw",
            "geidea",
            "otp",
            "cfg-01",
            "cfg-02",
            "ord-01",
            "ord-02",
            "ord-03",
            "ord-04",
            "ord-05",
            "ord-06",
            "driv-ful-04",
            "orderstatus",
            "cust-pay",
        ]
    ):
        return "P0"
    if any(k in t for k in ["notif", "sup", "disp", "tickets", "set-0", "settlement", "orders", "slot"]):
        return "P1"
    return "P2"


def build_weekly_block(snapshots):
    now_utc = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = [
        START_MARKER,
        f"## التقرير الأسبوعي التلقائي (Updated {now_utc})",
        "",
        "### 1. الحالة العامة للمستودعات الخمسة (Repos Snapshot)",
        "",
        "| المستودع | التذاكر المفتوحة | Open PRs | آخر Commit على `main` |",
        "|---|---:|---:|---|",
    ]

    by_assignee = {}
    p0_list = []
    p1_list = []

    for snap in snapshots:
        r = snap["repo"]
        open_cnt = len(snap["open_issues"])
        pr_cnt = len(snap["open_prs"])
        c = snap["latest_commit"]
        c_msg = c["commit"]["message"].splitlines()[0][:55].replace("|", "\\|") if c else ""
        c_str = f"`{c['sha'][:7]}` ({c['commit']['author']['date'][:10]}): {c_msg}" if c else "-"
        lines.append(f"| [`{r}`](https://github.com/{ORG}/{r}) | **{open_cnt}** | {pr_cnt} | {c_str} |")

        for iss in snap["open_issues"]:
            prio = classify_priority(iss["title"])
            entry = (r, iss["number"], iss["title"], iss["html_url"], prio)
            if prio == "P0":
                p0_list.append(entry)
            elif prio == "P1":
                p1_list.append(entry)

            assignees = [a["login"] for a in iss.get("assignees", [])] or ["Unassigned"]
            for a in assignees:
                by_assignee.setdefault(a, []).append(entry)

    lines.extend([
        "",
        f"### 2. المهام ذات الأولوية القصوى — P0 ({len(p0_list)} تذكرة مفتوحة)",
        "",
        "| المستودع | التذكرة | الأولوية | المسؤول |",
        "|---|---|---|---|",
    ])
    for snap in snapshots:
        r = snap["repo"]
        for iss in snap["open_issues"]:
            if classify_priority(iss["title"]) == "P0":
                owners = ", ".join(f"@{a['login']}" for a in iss.get("assignees", [])) or "_unassigned_"
                title_clean = iss["title"].replace("|", "\\|")
                lines.append(f"| `{r}` | [#{iss['number']} {title_clean}]({iss['html_url']}) | 🔴 **P0** | {owners} |")

    lines.extend([
        "",
        "### 3. توزيع العمل الحالي حسب كل عضو في الفريق (Who Is Working On What)",
        "",
        "| العضو | الدور | إجمالي المفتوح | توزيع المهام (P0 / P1 / P2) | أبرز التذاكر المفتوحة |",
        "|---|---|---:|---|---|",
    ])

    ordered_members = list(TEAM_ROLES.keys()) + sorted([m for m in by_assignee if m not in TEAM_ROLES])
    for member in ordered_members:
        items = by_assignee.get(member, [])
        role = TEAM_ROLES.get(member, "Contributor" if member != "Unassigned" else "-")
        p0_c = sum(1 for x in items if x[4] == "P0")
        p1_c = sum(1 for x in items if x[4] == "P1")
        p2_c = sum(1 for x in items if x[4] == "P2")
        sorted_items = sorted(items, key=lambda x: (x[4], x[0], x[1]))[:4]
        top_links = "<br>".join(f"[{x[0].replace('jaii-', '')}#{x[1]}]({x[3]}) ({x[4]})" for x in sorted_items) or "-"
        mention = f"`@{member}`" if member != "Unassigned" else "_Unassigned_"
        lines.append(f"| {mention} | {role} | **{len(items)}** | 🔴 {p0_c} / 🟠 {p1_c} / 🟡 {p2_c} | {top_links} |")

    lines.extend([
        "",
        f"### 4. ملخص المهام ذات الأولوية العالية — P1 ({len(p1_list)} تذكرة)",
        "<details><summary>عرض قائمة P1 كاملة</summary>",
        "",
        "| المستودع | التذكرة | المسؤول |",
        "|---|---|---|",
    ])
    for snap in snapshots:
        r = snap["repo"]
        for iss in snap["open_issues"]:
            if classify_priority(iss["title"]) == "P1":
                owners = ", ".join(f"@{a['login']}" for a in iss.get("assignees", [])) or "_unassigned_"
                title_clean = iss["title"].replace("|", "\\|")
                lines.append(f"| `{r}` | [#{iss['number']} {title_clean}]({iss['html_url']}) | {owners} |")

    lines.extend([
        "",
        "</details>",
        "",
        END_MARKER,
    ])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--epic", type=int, default=4, help="Master Tracker epic number in jaii-plat/jaii-planning")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    token = get_token()
    with ThreadPoolExecutor(max_workers=5) as ex:
        snaps = [f.result() for f in [ex.submit(fetch_repo_snapshot, r, token) for r in REPOS]]

    block = build_weekly_block(snaps)
    if args.dry_run:
        print(block)
        return

    iss = gh_req("GET", f"https://api.github.com/repos/{ORG}/jaii-planning/issues/{args.epic}", token)
    body = (iss.get("body") or "").replace("\r\n", "\n")
    s_idx = body.find(START_MARKER)
    e_idx = body.find(END_MARKER)
    if s_idx >= 0 and e_idx > s_idx:
        new_body = body[:s_idx] + block + body[e_idx + len(END_MARKER):]
    else:
        new_body = body.rstrip() + "\n\n" + block + "\n"

    gh_req("PATCH", f"https://api.github.com/repos/{ORG}/jaii-planning/issues/{args.epic}", token, {"body": new_body})
    print(f"Updated jaii-planning#{args.epic} weekly tracker cleanly.")


if __name__ == "__main__":
    main()
