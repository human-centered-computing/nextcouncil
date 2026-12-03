"""Synthetic NextCouncil decision kernel. Never connects to real identities or release services."""
from dataclasses import dataclass
import sqlite3
from datetime import datetime, timezone
import re
import uuid

class Denied(ValueError):
    pass

@dataclass(frozen=True)
class Principal:
    id: str
    human: bool

@dataclass(frozen=True)
class Delegation:
    actor: str
    domains: frozenset[str]
    until: datetime
    active: bool = True
    contested: bool = False
    conflicts: frozenset[str] = frozenset()
    appeal: bool = False

class CouncilPilot:
    """Only fictional actors/mandates supplied by the test harness. All decisions advisory."""
    def __init__(self, principals, delegations, database=":memory:", now=None):
        self.principals={p.id:p for p in principals}
        if any(not p.startswith("synthetic-") for p in self.principals):
            raise ValueError("Synthetic principals only")
        self.delegations={d.actor:d for d in delegations}
        self.clock=now or (lambda:datetime.now(timezone.utc))
        self.db=sqlite3.connect(database, isolation_level=None)
        self.db.row_factory=sqlite3.Row
        self.db.executescript("""
        CREATE TABLE IF NOT EXISTS cases(
            id TEXT PRIMARY KEY, owner TEXT NOT NULL, domain TEXT NOT NULL, revision TEXT NOT NULL,
            version INTEGER NOT NULL, authors TEXT NOT NULL, verified INTEGER NOT NULL,
            serious_risk INTEGER NOT NULL, disputed INTEGER NOT NULL);
        CREATE TABLE IF NOT EXISTS decisions(
            id TEXT PRIMARY KEY, case_id TEXT NOT NULL, version INTEGER NOT NULL, revision TEXT NOT NULL,
            reviewer TEXT NOT NULL, outcome TEXT NOT NULL, rationale TEXT NOT NULL,
            predecessor TEXT, advisory_only INTEGER NOT NULL CHECK (advisory_only=1));
        CREATE TABLE IF NOT EXISTS audit(
            id INTEGER PRIMARY KEY AUTOINCREMENT, case_id TEXT, actor TEXT, event TEXT, outcome TEXT);
        """)
    def _human(self, actor):
        p=self.principals.get(actor)
        if not p or not p.human:raise Denied("verified synthetic human required")
    def _revision(self, revision):
        if not isinstance(revision,str) or not re.fullmatch(r"[0-9a-f]{64}",revision):
            raise Denied("exact evidence digest required")
    def _case(self, case):
        row=self.db.execute("SELECT * FROM cases WHERE id=?",(case,)).fetchone()
        if not row:raise Denied("case unavailable")
        return row
    def _audit(self, case, actor, op, outcome):
        safe_actor=actor if actor in self.principals else "unknown"
        self.db.execute("INSERT INTO audit(case_id,actor,event,outcome) VALUES(?,?,?,?)",(case,safe_actor,op,outcome))
    def _write(self, case, actor, event, action):
        self.db.execute("BEGIN IMMEDIATE")
        try:
            value=action()
            self._audit(case,actor,event,"RECORDED")
            self.db.execute("COMMIT")
            return value
        except Denied:
            self.db.execute("ROLLBACK")
            self._audit(case,actor,event,"DENIED")
            raise
        except Exception:
            self.db.execute("ROLLBACK")
            raise
    def submit(self, actor, domain, revision, authors, *, verified=False, serious_risk=False, disputed=False):
        """Evidence verification and risk flags in this pilot are test fixtures, not user attestations."""
        self._human(actor);self._revision(revision)
        if not domain or any(a not in self.principals for a in authors):raise Denied("invalid synthetic case")
        case=str(uuid.uuid4())
        authors=sorted(set(authors)|{actor})
        self._write(case,actor,"SUBMIT",lambda:self.db.execute(
            "INSERT INTO cases VALUES(?,?,?,?,1,?,?,?,?)",
            (case,actor,domain,revision,"|".join(authors),int(verified),int(serious_risk),int(disputed))))
        return case
    def revise(self, actor, case, version, revision, *, verified=False, serious_risk=False, disputed=False):
        self._revision(revision)
        def action():
            self._human(actor);row=self._case(case)
            if actor!=row["owner"] or row["version"]!=version:raise Denied("invalid owner or stale case version")
            self.db.execute("UPDATE cases SET revision=?,version=version+1,verified=?,serious_risk=?,disputed=? WHERE id=?",
                (revision,int(verified),int(serious_risk),int(disputed),case))
            return version+1
        return self._write(case,actor,"REVISE",action)
    def _eligible(self, actor, row, appeal=False):
        self._human(actor)
        d=self.delegations.get(actor)
        if not d or not d.active or d.contested or d.until<=self.clock() or row["domain"] not in d.domains or (appeal and not d.appeal):
            raise Denied("no active independent scoped mandate")
        if actor in row["authors"].split("|") or row["id"] in d.conflicts:
            raise Denied("author, owner or conflicted reviewer cannot decide")
    def decide(self, actor, case, version, revision, outcome, rationale, *, predecessor=None):
        """Only advisory decisions. No production gate or automatic condition satisfaction exists."""
        def action():
            row=self._case(case);self._eligible(actor,row,predecessor is not None)
            if row["version"]!=version or row["revision"]!=revision:raise Denied("stale case or evidence revision")
            if outcome not in {"APPROVED","CONDITIONAL","CORRECTION_REQUIRED","DEFERRED","WITHHELD"} or not isinstance(rationale,str) or not rationale.strip() or len(rationale)>8192:
                raise Denied("reasoned recognized decision required")
            if outcome in {"APPROVED","CONDITIONAL"} and (not row["verified"] or row["serious_risk"] or row["disputed"]):
                raise Denied("evidence insufficient or serious harm/dispute unresolved")
            if predecessor is None:
                if self.db.execute("SELECT 1 FROM decisions WHERE case_id=? AND version=?",(case,version)).fetchone():
                    raise Denied("decision already exists; use independent appeal or new revision")
            else:
                original=self.db.execute("SELECT * FROM decisions WHERE id=? AND case_id=? AND version=?",(predecessor,case,version)).fetchone()
                if not original or original["reviewer"]==actor:raise Denied("independent eligible appeal reviewer required")
                if self.db.execute("SELECT 1 FROM decisions WHERE case_id=? AND version=? AND reviewer=?",(case,version,actor)).fetchone():
                    raise Denied("original participant cannot decide appeal")
                if self.db.execute("SELECT 1 FROM decisions WHERE predecessor=?",(predecessor,)).fetchone():
                    raise Denied("appeal already decided; no overwrite")
            decision=str(uuid.uuid4())
            self.db.execute("INSERT INTO decisions VALUES(?,?,?,?,?,?,?,?,1)",
                (decision,case,version,revision,actor,outcome,rationale,predecessor))
            return {"decisionId":decision,"caseId":case,"revision":revision,"version":version,"outcome":outcome,"advisoryOnly":True,"releaseAuthorized":False}
        return self._write(case,actor,"APPEAL" if predecessor else "DECIDE",action)
    def read_case(self, actor, case):
        self._human(actor)
        row=self._case(case)
        if actor!=row["owner"]:self._eligible(actor,row)
        return {"caseId":row["id"],"version":row["version"],"revision":row["revision"],"domain":row["domain"],"advisoryOnly":True}
