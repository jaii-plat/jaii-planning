#!/usr/bin/env python3
"""Updates the JAII Platform Master Tracker Epic (#4) in jaii-plat/jaii-planning across all 5 repos & their Epics."""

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

TRACKER_START = "<!-- tracker:start -->"
TRACKER_END = "<!-- tracker:end -->"
WEEKLY_START = "<!-- weekly-tracker:start -->"
WEEKLY_END = "<!-- weekly-tracker:end -->"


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
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "jaii-weekly-tracker",
        "Content-Type": "application/json",
    }
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(req) as resp:
        raw = resp.read().decode("utf-8")
        return json.loads(raw) if raw else {}


def is_epic_issue(issue):
    title_u = issue["title"].upper()
    labels = {l["name"].lower() for l in issue.get("labels", [])}
    return "epic" in labels or title_u.startswith("EPIC") or "[EPIC]" in title_u


def fetch_repo_snapshot(repo, token):
    all_issues = []
    page = 1
    while True:
        batch = gh_req(
            "GET",
            f"https://api.github.com/repos/{ORG}/{repo}/issues?state=all&per_page=100&page={page}",
            token,
        )
        if not batch:
            break
        all_issues.extend([i for i in batch if "pull_request" not in i])
        if len(batch) < 100:
            break
        page += 1

    open_issues = [i for i in all_issues if i["state"] == "open"]
    epics = [i for i in all_issues if is_epic_issue(i)]
    prs = gh_req("GET", f"https://api.github.com/repos/{ORG}/{repo}/pulls?state=open&per_page=30", token)
    commits = gh_req("GET", f"https://api.github.com/repos/{ORG}/{repo}/commits?per_page=1", token)
    top_commit = commits[0] if commits else None
    return {
        "repo": repo,
        "all_issues": all_issues,
        "open_issues": open_issues,
        "epics": sorted(epics, key=lambda x: (x["state"] != "open", x["number"])),
        "open_prs": prs,
        "latest_commit": top_commit,
    }


def make_bar(done, total, width=20):
    filled = int(round(width * done / total)) if total > 0 else 0
    return ("█" * filled) + ("░" * (width - filled))


def epic_status_badge(epic):
    if epic["state"] == "closed":
        reason = epic.get("state_reason") or "completed"
        return "🚫 Won't do" if reason == "not_planned" else "✅ Done"
    lbls = {l["name"].lower() for l in epic.get("labels", [])}
    if "status: blocked" in lbls:
        return "⛔ Blocked"
    if "status: in review" in lbls:
        return "👀 In review"
    sub = epic.get("sub_issues_summary") or {}
    if "status: in progress" in lbls or sub.get("completed", 0) > 0:
        return "🚧 In progress"
    return "📋 To do"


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


def build_epics_tracker_block(snapshots, planning_epics):
    now_utc = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    all_epics = []
    for snap in snapshots:
        for e in snap["epics"]:
            all_epics.append((snap["repo"], e))

    total_epics = len(all_epics)
    done_epics = sum(1 for _, e in all_epics if epic_status_badge(e) == "✅ Done")
    in_prog = sum(1 for _, e in all_epics if epic_status_badge(e) == "🚧 In progress")
    in_rev = sum(1 for _, e in all_epics if epic_status_badge(e) == "👀 In review")
    blocked = sum(1 for _, e in all_epics if epic_status_badge(e) == "⛔ Blocked")
    todo = sum(1 for _, e in all_epics if epic_status_badge(e) == "📋 To do")
    wont = sum(1 for _, e in all_epics if epic_status_badge(e) == "🚫 Won't do")
    pct = int(round(100.0 * done_epics / total_epics)) if total_epics else 0

    def share(c):
        return f"{int(round(100.0 * c / total_epics))}%" if total_epics else "0%"

    lines = [
        TRACKER_START,
        "## Cross-Repo Epics Tracker (All 5 Application Repositories)",
        "",
        f"_Updated {now_utc} by `scripts/update_weekly_tracker.py` across `{ORG}` (`backend`, `frontend`, `customer-app`, `laundry-app`, `driver-app`). Do not edit between markers._",
        "",
        f"**Progress:** `{make_bar(done_epics, total_epics)}` **{done_epics} of {total_epics} Repo Epics done ({pct}%)**",
        "",
        "| Status | Epics | Share |",
        "|---|---:|---:|",
        f"| ✅ Done | {done_epics} | {share(done_epics)} |",
        f"| 🚧 In progress | {in_prog} | {share(in_prog)} |",
        f"| 👀 In review | {in_rev} | {share(in_rev)} |",
        f"| ⛔ Blocked | {blocked} | {share(blocked)} |",
        f"| 📋 To do | {todo} | {share(todo)} |",
        f"| 🚫 Won't do | {wont} | {share(wont)} |",
        f"| **Total** | **{total_epics}** | **100%** |",
        "",
        "### By Repository (حالة الملاحم حسب كل مستودع)",
        "",
        "| Repository | Total Epics | ✅ Done | 🚧 Open | Child Sub-Issues (Done/Total) | Epic Completion |",
        "|---|---:|---:|---:|---:|---|",
    ]

    for snap in snapshots:
        r = snap["repo"]
        es = snap["epics"]
        t_c = len(es)
        d_c = sum(1 for e in es if e["state"] == "closed")
        o_c = t_c - d_c
        sub_d = sum((e.get("sub_issues_summary") or {}).get("completed", 0) for e in es)
        sub_t = sum((e.get("sub_issues_summary") or {}).get("total", 0) for e in es)
        r_pct = int(round(100.0 * d_c / t_c)) if t_c else 0
        lines.append(
            f"| [`{r}`](https://github.com/{ORG}/{r}) | {t_c} | {d_c} | {o_c} | {sub_d} / {sub_t} | `{make_bar(d_c, t_c, 10)}` **{r_pct}%** |"
        )

    lines.extend([
        "",
        f"### All Epics Across the 5 Repositories ({total_epics} Epics)",
        "",
        "| Repository | Epic | Status | Sub-Issues | Owner |",
        "|---|---|---|---|---|",
    ])

    for repo, e in all_epics:
        st = epic_status_badge(e)
        sub = e.get("sub_issues_summary") or {}
        s_tot = sub.get("total", 0)
        s_done = sub.get("completed", 0)
        s_pct = sub.get("percent_completed", 0)
        sub_str = f"{s_done}/{s_tot} ({s_pct}%)" if s_tot else "-"
        owners = ", ".join(f"@{a['login']}" for a in e.get("assignees", [])) or "_unassigned_"
        title_clean = e["title"].replace("|", "\\|")
        lines.append(f"| `{repo}` | [#{e['number']} {title_clean}]({e['html_url']}) | {st} | {sub_str} | {owners} |")

    if planning_epics:
        lines.extend([
            "",
            "### Planning Coordination Epics (`jaii-planning`)",
            "",
            "| Epic | Status | Sub-Issues |",
            "|---|---|---|",
        ])
        for pe in planning_epics:
            sub = pe.get("sub_issues_summary") or {}
            sub_str = f"{sub.get('completed', 0)}/{sub.get('total', 0)} ({sub.get('percent_completed', 0)}%)" if sub.get("total", 0) else "-"
            lines.append(f"| [#{pe['number']} {pe['title'].replace('|', '\\|')}]({pe['html_url']}) | {epic_status_badge(pe)} | {sub_str} |")

    lines.append(TRACKER_END)
    return "\n".join(lines)


def build_weekly_block(snapshots):
    now_utc = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = [
        WEEKLY_START,
        f"## التقرير الأسبوعي التلقائي (Updated {now_utc})",
        "",
        "### 1. الحالة العامة للمستودعات الخمسة (Repos Snapshot)",
        "",
        "| المستودع | الملاحم (مكتمل/إجمالي) | التذاكر المفتوحة | Open PRs | آخر Commit على `main` |",
        "|---|---:|---:|---:|---|",
    ]

    by_assignee = {}
    p0_list = []
    p1_list = []

    for snap in snapshots:
        r = snap["repo"]
        open_cnt = len(snap["open_issues"])
        epics_tot = len(snap["epics"])
        epics_done = sum(1 for e in snap["epics"] if e["state"] == "closed")
        pr_cnt = len(snap["open_prs"])
        c = snap["latest_commit"]
        c_msg = c["commit"]["message"].splitlines()[0][:55].replace("|", "\\|") if c else ""
        c_str = f"`{c['sha'][:7]}` ({c['commit']['author']['date'][:10]}): {c_msg}" if c else "-"
        lines.append(
            f"| [`{r}`](https://github.com/{ORG}/{r}) | **{epics_done} / {epics_tot}** | **{open_cnt}** | {pr_cnt} | {c_str} |"
        )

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
        WEEKLY_END,
    ])
    return "\n".join(lines)


def replace_or_append(body, start_marker, end_marker, block):
    s_idx = body.find(start_marker)
    e_idx = body.find(end_marker)
    if s_idx >= 0 and e_idx > s_idx:
        return body[:s_idx] + block + body[e_idx + len(end_marker):]
    return body.rstrip() + "\n\n" + block + "\n"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--epic", type=int, default=4, help="Master Tracker epic number in jaii-plat/jaii-planning")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    token = get_token()
    with ThreadPoolExecutor(max_workers=5) as ex:
        snaps = [f.result() for f in [ex.submit(fetch_repo_snapshot, r, token) for r in REPOS]]

    planning_issues = gh_req("GET", f"https://api.github.com/repos/{ORG}/jaii-planning/issues?state=all&per_page=50", token)
    planning_epics = [i for i in planning_issues if "pull_request" not in i and i["number"] != args.epic]
    planning_epics.sort(key=lambda x: x["number"])

    tracker_block = build_epics_tracker_block(snaps, planning_epics)
    weekly_block = build_weekly_block(snaps)

    if args.dry_run:
        print(tracker_block)
        print("\n" + "=" * 40 + "\n")
        print(weekly_block)
        return

    iss = gh_req("GET", f"https://api.github.com/repos/{ORG}/jaii-planning/issues/{args.epic}", token)
    body = (iss.get("body") or "").replace("\r\n", "\n")
    body = replace_or_append(body, TRACKER_START, TRACKER_END, tracker_block)
    body = replace_or_append(body, WEEKLY_START, WEEKLY_END, weekly_block)

    gh_req("PATCH", f"https://api.github.com/repos/{ORG}/jaii-planning/issues/{args.epic}", token, {"body": body})
    print(f"Updated jaii-planning#{args.epic} cross-repo Epics tracker + weekly snapshot cleanly.")


if __name__ == "__main__":
    main()
