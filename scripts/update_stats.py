#!/usr/bin/env python3
"""Collect public GitHub statistics; never invent unavailable metrics.

Only the repository-scoped GITHUB_TOKEN is used. No PAT or third-party
statistics service is required. This script queries GitHub's official API.
"""
from collections import Counter
from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

ROOT = Path(__file__).resolve().parents[1]
USERNAME = json.loads((ROOT / "profile.json").read_text(encoding="utf-8"))["username"]
TOKEN = os.environ.get("GITHUB_TOKEN")
BASE = "https://api.github.com"


def api(path, payload=None):
    headers = {"Accept": "application/vnd.github+json",
               "User-Agent": "Prateek-OS-profile-stats",
               "X-GitHub-Api-Version": "2022-11-28"}
    if TOKEN:
        headers["Authorization"] = "Bearer " + TOKEN
    if payload is not None:
        headers["Content-Type"] = "application/json"
    req = Request(BASE + path, data=json.dumps(payload).encode() if payload else None,
                  headers=headers)
    with urlopen(req, timeout=30) as response:
        return json.load(response)


def collect():
    now = datetime.now(timezone.utc)
    login = quote(USERNAME, safe="")
    user = api("/users/" + login)
    repos = []
    for page in range(1, 101):
        path = "/users/" + login + "/repos?" + urlencode(
            {"type": "owner", "per_page": 100, "page": page})
        batch = api(path)
        repos.extend(repo for repo in batch if repo.get("private") is False)
        if len(batch) < 100:
            break
    sources = [repo for repo in repos if not repo.get("fork")]
    # Use primary language by repository count, not an inflated byte total.
    langs = Counter(repo["language"] for repo in sources
                    if repo.get("language") and repo["name"].lower() != USERNAME.lower())
    stats = {"public_repos": user["public_repos"],
             "stars": sum(repo["stargazers_count"] for repo in sources),
             "followers": user["followers"],
             "contributions": None, "commits": None, "pull_requests": None, "issues": None,
             "languages": [{"name": k, "count": v} for k, v in
                           sorted(langs.items(), key=lambda item: (-item[1], item[0]))],
             "updated": now.date().isoformat(), "status": "Public GitHub API snapshot"}
    # Contribution fields are optional; REST metrics still update if this
    # repository-scoped token cannot access GraphQL contribution information.
    if TOKEN:
        query = """
        query($login: String!, $from: DateTime!, $to: DateTime!) {
          user(login: $login) {
            contributionsCollection(from: $from, to: $to) {
              contributionCalendar { totalContributions }
              totalCommitContributions
              totalPullRequestContributions
              totalIssueContributions
            }
          }
        }
        """
        try:
            result = api("/graphql", {"query": query, "variables": {
                "login": USERNAME,
                "from": (now - timedelta(days=365)).isoformat(),
                "to": now.isoformat()}})
            coll = result["data"]["user"]["contributionsCollection"]
            stats.update(contributions=coll["contributionCalendar"]["totalContributions"],
                         commits=coll["totalCommitContributions"],
                         pull_requests=coll["totalPullRequestContributions"],
                         issues=coll["totalIssueContributions"])
        except (HTTPError, URLError, TimeoutError, KeyError, TypeError, ValueError):
            print("Contribution totals unavailable; keeping the display honest.")
    return stats


if __name__ == "__main__":
    data = collect()
    # Do not overwrite a valid snapshot if the REST requests fail.
    (ROOT / "profile_stats.json").write_text(json.dumps(data, indent=2) + "\n",
                                             encoding="utf-8")
    print("Refreshed public GitHub statistics.")
