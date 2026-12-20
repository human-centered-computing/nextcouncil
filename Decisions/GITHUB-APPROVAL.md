# Council approval with a GitHub account

**Status:** Proposed workflow. This records a member's vote against a specific revision; it does not create Council membership, confer authority, or claim a legal electronic signature. Existing decisions remain unchanged.

## Cast a vote

1. Open a Council proposal PR. Before collecting votes, record the decision ID, scope, immutable proposal commit, authorized voter accounts (GitHub login and numeric user ID), and the applicable voting threshold. A GitHub account is not Council authority; consult the roster and documented mandate. For a unanimous decision, every eligible member must explicitly vote in favor.
2. On the frozen proposal, open **Files changed → Review changes**. Each eligible human uses their own GitHub account to submit **Approve** or **Request changes** and references the decision ID. Record abstention explicitly; no response is not a vote. Never let an AI, bot, delegate or shared account cast a human vote.
3. Check the actual GitHub review, not text pasted into the decision. Match the author’s stable account ID to the roster, match the review’s `commit_id` to the frozen proposal, and confirm the vote was not dismissed or withdrawn. Use the review permalink, ID, state and submission time. Comments, emoji, a merge and CI success are not approval. A new proposal revision requires fresh votes; use a separate record for collecting evidence so it does not change the frozen proposal. Conflicting or unclear votes need clarification from the account holder before counting.

### If the voter authored the PR

GitHub does not allow authors to approve their own PR. Use a proposal PR authored by a separate, authorized identity that is not voting. If that is not possible, **only if the Council's adopted voting policy expressly allows it**, the member can make a separate signed vote commit themselves. It must contain the decision ID, frozen proposal SHA and explicit vote in `Votes/<decision-id>/<github-login>.md`. Verify that the signature belongs to the member’s independently enrolled signing key and link the vote commit. Do not accept a service-generated `web-flow` signature or a maintainer's commit on their behalf as this alternative. This does not replace a required GitHub branch review or bypass repository rules; if the requirements cannot be met, keep the decision pending.

## One decision record

In `Decisions/`, maintain one record per decision, including the frozen proposal link, voting threshold, account IDs as appropriate to the audience, vote links and result. Use [the evidence template](GITHUB-VOTE-EVIDENCE.md). Close the record only after the actual evidence is verified. Do not publish email addresses, keys, private membership evidence or private deliberation. Restrict non-public evidence to the authorized audience. Do not backfill a GitHub vote where only an earlier chat approval exists.

### Verification workflow

The read-only [vote verifier and policy setup](VotePolicies/README.md) checks GitHub reviews for a decision already registered on main. It does not sign, change permissions, or publish.

References: [Reviewing a PR](https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/reviewing-proposed-changes-in-a-pull-request) · [Review API](https://docs.github.com/en/rest/pulls/reviews) · [Commit signature verification](https://docs.github.com/en/authentication/managing-commit-signature-verification/about-commit-signature-verification).
