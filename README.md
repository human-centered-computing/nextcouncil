[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

# NextCouncil

**NextLife module.**

![NextCouncil: Independent human review](assets/module-cover.webp)

[Proposed GitHub-account voting workflow](Decisions/GITHUB-APPROVAL.md)

## NextLife Human Council
The NextLife Human Council is an independent human body that brings together diverse expertise and the experience of affected people. **NextCouncil** is the module that documents its reviews and decisions; it is not the Council itself.
- **Equal voice:** There is no chair, fixed set of seats or hierarchy of members. Software, design, legal, domain and lived expertise receive equal consideration. Members take responsibility within their competence and documented remit; equal voice is not universal approval authority.
- **Review and approval:** When needed, the Council considers human needs, ethical rules, rights and evidence of benefit at any stage. An authorized, independent and non-conflicted member may decide an ordinary case. Serious risk, an appeal, a conflict or insufficient expertise requires additional independent review. A human decides; NextApproval records the decision against the reviewed revision.
- **Working groups:** The Council may convene topic-specific groups to review issues and record findings and recommendations. A group has no approval authority without explicit, documented delegation and creates no membership hierarchy.
- **AI and evidence:** NextHuman defines the collaboration and evaluation criteria. NextHumanAI organizes evidence and flags gaps. NextAudit independently checks evidence. AI neither serves as a member nor makes decisions.

This is a design update. It does not activate membership, delegated authority or binding approval processes.

## NextLife governance rule: human roles and groups

**Every human role performing work on behalf of NextLife, and every human council or working group within NextLife, is defined under the NextLife Human Council and documented in NextCouncil.** The software does not create authority. Record the role’s responsibilities, competence, access limits, delegation and conflict safeguards. Membership, job titles and equal voice do not grant blanket approval authority. Users, research participants and affected people do not become Council members merely by participating.

Use English directory names and canonical English `README.md` files, with Turkish and German translations where the structure is documented. Mirror the relevant role paths in NextEthics: NextCouncil owns role descriptions and mandates; NextEthics owns versioned ethical rules, with reciprocal links in the same language. Applications retain their own workflows and records.

- **Current example:** [NextArticle Authors and Reviewers](NextArticle/README.md) ↔ [matching NextEthics rules](https://github.com/human-centered-computing/nextethics/blob/main/NextArticle/README.md).
- **Future example:** a `Developers` group can record scoped human developer responsibilities here; development work stays in NextDeveloper. No group or appointment is activated by this example.

## NextArticle Research and Peer Review Working Group

The Council may create a dedicated human working group for scholarly work. Authors, independent domain/methods reviewers and ethics reviewers are assigned separately; no one independently reviews their own work. NextEthics provides the rules, and authorized people perform review and decide. NextCouncil records assignments and governance decisions, NextApproval records authorized human approvals, and [NextArticle](https://github.com/human-centered-computing/nextarticle/blob/main/PEER-REVIEW.md) holds the manuscript and peer-review workspace. The group does not change equal voice or the requirement for an explicit documented mandate; this document appoints or authorizes no one.

[NextArticle working group](NextArticle/README.md)

## Role in NextLife

Authorized people set ethical rules and decide project approvals within their mandate. NextApproval records their decisions.

### Scope and safeguards

Records evidence, the reason for the decision and follow-up. The tool does not appoint Council members or confer authority.

## Related modules

- [NextEthics](https://github.com/human-centered-computing/nextethics/blob/main/README.md) · Documents ethical rules and safeguards set by authorized people.
- [NextApproval](https://github.com/human-centered-computing/nextapproval/blob/main/README.md) · Records an authorized human decision for the reviewed project revision.
- [NextAudit](https://github.com/human-centered-computing/nextaudit/blob/main/README.md) · Independently checks evidence and exact revisions; it does not decide approvals.
- [NextHuman](https://github.com/human-centered-computing/nexthuman/blob/main/README.md) · Defines human–AI collaboration and its evaluation criteria.
- [NextHumanAI](https://github.com/human-centered-computing/nextroadmap/blob/main/NextHumanAI/README.md) · Specialized support built on NextAI; it organizes evidence and flags gaps or contradictions. It does not decide.

## Existing documentation

**Status:** Founding software workspace — documentation only. No running application, active Council, appointments, case decisions, or release gate.

NextCouncil is the independent digital case-management application for human-centered governance and review in the Human-Centered Computing (HCC) ecosystem. Its purpose is to support efficient, accountable, evidence-based decisions by qualified independent humans without imposing a presidency, fixed Council size, quorum or collective vote for ordinary cases.

- [Human-Centered Review Council (HCRC)](https://github.com/human-centered-computing/human-centered-review-council) defines the institutional rules and human authority. It is not the software.
- [NextRoadmap: NextCouncil](https://github.com/human-centered-computing/nextroadmap/tree/main/NextCouncil) tracks the proposal and implementation prerequisites.
- [HCC policies](https://github.com/human-centered-computing/.github/blob/main/POLICIES.md) apply to all work.

## Place in NextLife

![NextCouncil: Independent human review. Project approval decision.](assets/module-relationships.en.svg)

Within its delegated authority, the HCRC determines ethical rules and safeguards through [NextEthics](https://github.com/human-centered-computing/nextethics/blob/main/README.md) and makes project approval decisions using [NextApproval](https://github.com/human-centered-computing/nextapproval/blob/main/README.md). The council members decide; the software records the decision against the reviewed project revision.

## Technical design (proposed)

- [Requirements and review workflow](docs/REQUIREMENTS.md)
- [Synthetic pilot and acceptance tests](docs/SYNTHETIC-PILOT.md)

## Proposed capabilities

- Case intake, stable case IDs, project revision, required competence and authorized scope.
- A member and delegation register that references approved human appointments, acceptance, qualifications and conflicts. Identity or access alone does not create decision authority.
- Independent, asynchronous individual reviews; evidence references, human-benefit findings, reasoned decisions, conditions, corrective actions and follow-up.
- Mandatory additional independent scrutiny for serious risks, material disputes or missing expertise; conflicted or out-of-scope reviewers cannot approve.
- Independent appeals by a qualified non-conflicted reviewer who did not participate in the original decision. Defer if none is available.
- Versioned audit trail, correction and protected publication; confidentiality, least privilege and accessible multilingual interfaces.

## Governance boundary

The HCC founder selects members exclusively from existing HCC members under the Council's approved rules. Selection authority does not authorize intervention in a case or create a presidency. Each qualified, delegated, independent member may decide an ordinary case within scope. A project owner may provide evidence but cannot independently approve their own work. AI may assist with verified analysis and translation; it has no membership or approval authority. The software must fail closed if evidence, authority, independence or safeguards are insufficient.

NextCouncil does not perform outcome measurement (NextResult), independent evidence verification (NextAudit), project delivery (NextDeveloper), source management (NextCode), corrective task execution (NextProject/NextTask), or general voting (NextVote). It integrates with them through established provider-neutral contracts, and may use NextID/NextRole for access controls, NextStorage for protected evidence and NextLog for traceability. These are design intentions, not implemented integrations.

## Development and release

The initial private repository is for requirements and design. Implement and test a synthetic low-risk pilot only after separate human authorization and governance readiness. Do not collect real case data, grant production capabilities, or enable binding release gates until the Council and controls are formally approved. Keep project-specific code, tests and releases here; planning belongs in NextRoadmap. English is canonical; localization should be designed in. Organization software is intended to follow the HCC AGPL-3.0 default; an explicit license and artifact-specific exceptions must be verified before publication.
