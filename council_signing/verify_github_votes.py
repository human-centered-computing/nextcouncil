"""Read-only, exact-revision verifier for unanimous Council PR votes."""
import argparse
import json
import os
import re
from datetime import datetime
from pathlib import Path
from urllib.request import HTTPRedirectHandler, Request, build_opener

REPO = "human-centered-computing/nextcouncil"
SHA = re.compile(r"[0-9a-f]{40}\Z")
DECISION = re.compile(r"[A-Z0-9][A-Z0-9-]{1,79}\Z")
LOGIN = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}\Z")
ROOT = Path(__file__).resolve().parents[1]


def utc_stamp(value):
    if not isinstance(value, str) or not value.endswith("Z"):
        raise ValueError("Expected a UTC timestamp ending in Z")
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def policy_check(policy, decision):
    expected = {"schema", "decision_id", "pull_request", "proposal_sha", "threshold", "opens_at", "voters"}
    if not isinstance(policy, dict) or set(policy) != expected:
        raise ValueError("Invalid policy fields")
    if (type(policy["schema"]) is not int or policy["schema"] != 1
            or not DECISION.fullmatch(decision) or policy["decision_id"] != decision
            or policy["threshold"] != "unanimous"):
        raise ValueError("Invalid policy schema, decision ID or threshold")
    if type(policy["pull_request"]) is not int or policy["pull_request"] < 1:
        raise ValueError("Invalid pull request")
    if not isinstance(policy["proposal_sha"], str) or not SHA.fullmatch(policy["proposal_sha"]):
        raise ValueError("The full frozen proposal SHA is required")
    utc_stamp(policy["opens_at"])
    voters = policy["voters"]
    if not isinstance(voters, list) or not voters or len(voters) > 100:
        raise ValueError("The trusted policy must name one to 100 eligible voters")
    roster = {}
    handles = set()
    for v in voters:
        if (not isinstance(v, dict) or set(v) != {"id", "login"}
                or type(v["id"]) is not int or v["id"] < 1
                or not isinstance(v["login"], str) or not LOGIN.fullmatch(v["login"])):
            raise ValueError("Invalid voter entry")
        login = v["login"].lower()
        if v["id"] in roster or login in handles:
            raise ValueError("Duplicate account in roster")
        roster[v["id"]] = login
        handles.add(login)
    return roster


def proposal_check(policy, pr):
    head, base = pr.get("head") or {}, pr.get("base") or {}
    if (pr.get("number") != policy["pull_request"] or pr.get("state") != "open"
            or pr.get("draft") is not False or head.get("sha") != policy["proposal_sha"]
            or (base.get("repo") or {}).get("full_name", "").lower() != REPO
            or base.get("ref") != "main"):
        raise ValueError("The open, non-draft main-target PR must match the frozen proposal")
    user = pr.get("user") or {}
    if type(user.get("id")) is not int or user["id"] < 1:
        raise ValueError("Could not determine the PR author's account")
    return user["id"]


def vote_result(policy, pr, reviews):
    decision = policy["decision_id"]
    roster = policy_check(policy, decision)
    author_id = proposal_check(policy, pr)
    opened = utc_stamp(policy["opens_at"])
    latest = {}
    seen = set()
    for r in reviews:
        user = r.get("user") or {}
        uid = user.get("id")
        if type(uid) is not int or uid not in roster:
            continue
        # Membership comes from the separately approved roster, not repository role.
        if uid == author_id or user.get("type") != "User":
            continue
        login = user.get("login")
        if not isinstance(login, str) or login.lower() != roster[uid]:
            continue
        state = r.get("state")
        # Exact markers support explicit abstention/withdrawal without treating
        # a regular comment as a vote. GitHub review bodies are never printed.
        if state == "COMMENTED":
            body = r.get("body") or ""
            mapping = {f"ABSTAIN {decision} {policy['proposal_sha']}": "ABSTAINED",
                       f"WITHDRAW {decision} {policy['proposal_sha']}": "WITHDRAWN"}
            state = mapping.get(body.strip())
        if state not in {"APPROVED", "CHANGES_REQUESTED", "ABSTAINED", "WITHDRAWN", "DISMISSED"}:
            continue
        review_id = r.get("id")
        if type(review_id) is not int or review_id < 1 or review_id in seen:
            raise ValueError("Missing or duplicated review ID")
        if r.get("commit_id") != policy["proposal_sha"]:
            # A later formal review of a different revision does not carry assent.
            state = "DIFFERENT_REVISION"
        seen.add(review_id)
        try:
            stamp = utc_stamp(r["submitted_at"])
        except (KeyError, AttributeError, TypeError, ValueError) as exc:
            raise ValueError("A relevant review has no reliable timestamp") from exc
        if stamp < opened:
            continue
        old = latest.get(uid)
        if old is None or (stamp, review_id) > (old[0], old[1]):
            latest[uid] = (stamp, review_id, state)
    votes = []
    for v in policy["voters"]:
        uid = v["id"]
        if uid == author_id:
            state, link, when = "PR_AUTHOR_CANNOT_APPROVE", None, None
        elif uid not in latest:
            state, link, when = "MISSING", None, None
        else:
            stamp, rid, state = latest[uid]
            when = stamp.isoformat()
            link = f"https://github.com/{REPO}/pull/{policy['pull_request']}#pullrequestreview-{rid}"
        votes.append({"account": v["login"], "id": uid, "state": state,
                      "review": link, "submitted_at": when})
    return {"decision_id": decision, "proposal_sha": policy["proposal_sha"],
            "pull_request": policy["pull_request"],
            "unanimous": all(v["state"] == "APPROVED" for v in votes), "votes": votes}


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def github_json(suffix, token):
    request = Request("https://api.github.com/repos/" + REPO + suffix, headers={
        "Accept": "application/vnd.github+json", "Authorization": "Bearer " + token,
        "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "NextCouncil-vote-verifier"
    })
    # This endpoint and every suffix are selected locally; never follow an API-
    # supplied pagination URL, and never include the token in output.
    with build_opener(NoRedirect()).open(request, timeout=20) as response:
        return json.load(response)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("decision_id")
    args = parser.parse_args()
    decision = args.decision_id
    try:
        if not DECISION.fullmatch(decision):
            raise ValueError("Invalid decision ID")
        path = ROOT / "Decisions" / "VotePolicies" / (decision + ".json")
        policy = json.loads(path.read_text(encoding="utf-8"))
        policy_check(policy, decision)
        token = os.environ.get("GH_TOKEN")
        if not token:
            raise ValueError("A read-only GitHub token is required")
        target = f"/pulls/{policy['pull_request']}"
        pr = github_json(target, token)
        proposal_check(policy, pr)
        reviews = []
        for page in range(1, 51):
            batch = github_json(f"{target}/reviews?per_page=100&page={page}", token)
            if not isinstance(batch, list):
                raise ValueError("Invalid reviews response")
            reviews.extend(batch)
            if len(batch) < 100:
                break
        else:
            raise ValueError("Review history exceeds the verification limit")
        current = github_json(target, token)
        proposal_check(policy, current)
        result = vote_result(policy, current, reviews)
        result["trusted_policy_revision"] = os.environ.get("GITHUB_SHA")
        print(json.dumps(result, indent=2))
        return 0 if result["unanimous"] else 1
    except (ValueError, TypeError, KeyError, OSError) as exc:
        print(json.dumps({"unanimous": False, "error": str(exc)}))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
