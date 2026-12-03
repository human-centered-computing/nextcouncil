import unittest
from dataclasses import replace
from datetime import datetime, timedelta, timezone
from council import CouncilPilot, Delegation, Principal, Denied

class CouncilTests(unittest.TestCase):
    def setUp(self):
        self.now=datetime(2026,12,3,tzinfo=timezone.utc)
        names=["founder","a","b","c","producer","workload","unauthorized"]
        self.p=[Principal("synthetic-"+n,n!="workload") for n in names]
        end=self.now+timedelta(hours=1)
        self.delegations=[Delegation("synthetic-a",frozenset({"software"}),end,appeal=True),
                          Delegation("synthetic-b",frozenset({"software"}),end,appeal=True),
                          Delegation("synthetic-c",frozenset({"rights"}),end),
                          Delegation("synthetic-producer",frozenset({"software"}),end),
                          Delegation("synthetic-workload",frozenset({"software"}),end)]
        self.c=CouncilPilot(self.p,self.delegations,now=lambda:self.now)
        self.addCleanup(self.c.db.close)
        self.rev="a"*64
        self.case=self.c.submit("synthetic-producer","software",self.rev,[],verified=True)
    def approve(self,actor="synthetic-a",case=None,revision=None,version=1,**kw):
        return self.c.decide(actor,case or self.case,version,revision or self.rev,"APPROVED","Reasoned synthetic finding",**kw)
    def test_independent_advisory_decision(self):
        d=self.approve()
        self.assertTrue(d["advisoryOnly"])
        self.assertFalse(d["releaseAuthorized"])
        self.assertEqual(d["revision"],self.rev)
    def test_founder_author_ai_and_unqualified_cannot_decide(self):
        for actor in ["synthetic-founder","synthetic-producer","synthetic-workload","synthetic-c","synthetic-unauthorized"]:
            with self.subTest(actor=actor),self.assertRaises(Denied):self.approve(actor)
        self.assertEqual(self.c.db.execute("SELECT count(*) FROM decisions").fetchone()[0],0)
    def test_expired_revoked_and_contested_delegations(self):
        original=self.c.delegations["synthetic-a"]
        for d in [replace(original,until=self.now),replace(original,active=False),replace(original,contested=True),replace(original,conflicts=frozenset({self.case}))]:
            self.c.delegations["synthetic-a"]=d
            with self.assertRaises(Denied):self.approve()
    def test_missing_evidence_serious_risk_and_dispute_block_approval(self):
        for flags in [{"verified":False},{"verified":True,"serious_risk":True},{"verified":True,"disputed":True}]:
            case=self.c.submit("synthetic-producer","software",self.rev,[],**flags)
            with self.assertRaises(Denied):self.approve(case=case)
    def test_stale_revision_and_replayed_decision(self):
        self.approve()
        with self.assertRaises(Denied):self.approve()
        self.c.revise("synthetic-producer",self.case,1,"b"*64,verified=True)
        with self.assertRaises(Denied):self.approve()
        d=self.approve(revision="b"*64,version=2)
        self.assertEqual(d["revision"],"b"*64)
        self.assertEqual(self.c.db.execute("SELECT count(*) FROM decisions").fetchone()[0],2)
    def test_appeal_must_use_uninvolved_eligible_human(self):
        original=self.approve()["decisionId"]
        with self.assertRaises(Denied):self.approve(predecessor=original)
        with self.assertRaises(Denied):self.approve("synthetic-founder",predecessor=original)
        d=self.approve("synthetic-b",predecessor=original)
        self.assertEqual(d["outcome"],"APPROVED")
        with self.assertRaises(Denied):self.approve("synthetic-b",predecessor=original)
    def test_no_unauthorized_read_and_no_live_identity(self):
        with self.assertRaises(Denied):self.c.read_case("synthetic-unauthorized",self.case)
        with self.assertRaises(ValueError):CouncilPilot([Principal("real-user",True)],[])
    def test_conditional_is_never_release_authority(self):
        d=self.c.decide("synthetic-a",self.case,1,self.rev,"CONDITIONAL","Condition needs independent verification")
        self.assertFalse(d["releaseAuthorized"])
