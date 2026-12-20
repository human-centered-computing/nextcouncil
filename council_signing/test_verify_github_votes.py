import copy
import unittest

from verify_github_votes import REPO, policy_check, vote_result

SHA = "a" * 40
OTHER = "b" * 40
DECISION = "COUNCIL-EXAMPLE"
A = {"id": 101, "login": "example-alice"}
B = {"id": 202, "login": "example-bob"}


class Votes(unittest.TestCase):
    def setUp(self):
        self.policy = {"schema": 1, "decision_id": DECISION, "pull_request": 25,
                       "proposal_sha": SHA, "threshold": "unanimous",
                       "opens_at": "2026-12-20T10:00:00Z", "voters": [A, B]}
        self.pr = {"number": 25, "state": "open", "draft": False,
                   "head": {"sha": SHA}, "base": {"ref": "main", "repo": {"full_name": REPO}},
                   "user": {"id": 303}}
        self.a = self.review(A, 1)
        self.b = self.review(B, 2)

    def review(self, member, rid, state="APPROVED", sha=SHA, at="2026-12-20T10:01:00Z"):
        return {"id": rid, "user": {**member, "type": "User"}, "state": state,
                "commit_id": sha, "submitted_at": at}

    def check(self, reviews):
        return vote_result(self.policy, self.pr, reviews)

    def test_two_matching_votes(self):
        result = self.check([self.b, self.a])
        self.assertTrue(result["unanimous"])
        self.assertTrue(result["votes"][0]["review"].endswith("#pullrequestreview-1"))

    def test_absent_or_ineligible_vote(self):
        outsider = self.review({"id": 505, "login": "visitor"}, 3)
        self.assertFalse(self.check([self.a, outsider])["unanimous"])

    def test_stale_revision(self):
        self.b["commit_id"] = OTHER
        self.assertEqual(self.check([self.a, self.b])["votes"][1]["state"], "DIFFERENT_REVISION")

    def test_moved_head(self):
        self.pr["head"]["sha"] = OTHER
        with self.assertRaisesRegex(ValueError, "frozen"):
            self.check([self.a, self.b])

    def test_later_request_changes_blocks(self):
        latest = self.review(B, 3, "CHANGES_REQUESTED", at="2026-12-20T10:02:00Z")
        self.assertEqual(self.check([latest, self.a, self.b])["votes"][1]["state"], "CHANGES_REQUESTED")

    def test_dismissed_vote_blocks(self):
        self.b["state"] = "DISMISSED"
        self.assertFalse(self.check([self.a, self.b])["unanimous"])

    def test_abstain_and_withdraw(self):
        for tag, expected in [("ABSTAIN", "ABSTAINED"), ("WITHDRAW", "WITHDRAWN")]:
            r = self.review(B, 3, "COMMENTED", at="2026-12-20T10:02:00Z")
            r["body"] = f"{tag} {DECISION} {SHA}"
            self.assertEqual(self.check([self.a, self.b, r])["votes"][1]["state"], expected)

    def test_ordinary_comment_is_not_vote(self):
        r = self.review(B, 3, "COMMENTED")
        r["body"] = "Approve"
        self.assertFalse(self.check([self.a, r])["unanimous"])

    def test_bot_or_account_mismatch(self):
        bot, wrong_login = copy.deepcopy(self.b), copy.deepcopy(self.b)
        bot["user"]["type"] = "Bot"
        wrong_login["user"]["login"] = "different"
        self.assertFalse(self.check([self.a, bot, wrong_login])["unanimous"])

    def test_author_cannot_supply_review_vote(self):
        self.pr["user"]["id"] = A["id"]
        self.assertEqual(self.check([self.a, self.b])["votes"][0]["state"], "PR_AUTHOR_CANNOT_APPROVE")

    def test_vote_before_opening_excluded(self):
        self.b["submitted_at"] = "2026-12-20T09:59:59Z"
        self.assertEqual(self.check([self.a, self.b])["votes"][1]["state"], "MISSING")

    def test_duplicate_roster_account_rejected(self):
        self.policy["voters"] = [A, A]
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            policy_check(self.policy, DECISION)

    def test_duplicate_review_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplicated"):
            self.check([self.a, self.a, self.b])

    def test_draft_is_not_a_vote_target(self):
        self.pr["draft"] = True
        with self.assertRaisesRegex(ValueError, "non-draft"):
            self.check([self.a, self.b])

    def test_empty_roster_is_not_unanimous(self):
        self.policy["voters"] = []
        with self.assertRaisesRegex(ValueError, "eligible"):
            self.check([])
