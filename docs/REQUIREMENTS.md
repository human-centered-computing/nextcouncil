# NextCouncil — technical requirements (NC-01A)
 
**Status:** Proposed design, not implemented. **Revision:** 2026-11-26.  
**Authority:** The [Human-Centered Review Council charter, membership and procedures](https://github.com/human-centered-computing/human-centered-review-council) are the governing source; this specification cannot broaden their authority.

## 1. System boundary and actors

NextCouncil coordinates independent human reviews of exact HCC project revisions. It does not select Council members, replace the Council, measure human benefit, independently verify its own evidence, manage project delivery, grant production rights or enforce release gates.

| Actor | Proposed allowed actions | Explicit prohibition |
| --- | --- | --- |
| HCC founder | Select actual HCC members; record selection, consent and delegation through approved governance | No case/appeal override through founder status; selection is not a presidency |
| Authorized independent member | Claim and assess cases in documented domain; record reasoned human decision, recusal or objection | No self-review, conflicted/out-of-scope action, unverified approval or override of serious unresolved harm |
| Independent specialist / appeal reviewer | Provide scoped findings; independently assess disputes or appeals when delegated | No participation in appeal decision if involved in original decision; no expertise/authority inferred from membership alone |
| Project applicant / evidence provider | Submit a scoped request, supply authorized evidence, seek correction/appeal | Cannot approve own work or change review records |
| Administrative steward | Route cases, manage sanitized records and authorized access requests | No supervisory case authority or approval by virtue of administration |
| AI/workload | Produce clearly attributed evidence assistance, translation or analysis within permissions | No council membership, human credential, signature, approval, vote, authority grant or autonomous release |

No fixed membership count, chair, mandatory meeting or quorum. Ordinary review may be decided by one eligible human. Identity, system role, HCC membership and actual Council appointment/delegation are distinct records. Only existing HCC members may be selected by the founder. Selection requires documented eligibility, competence, consent, independence, conflicts and rationale; selection and scope records are independently reviewable. Material conflicts or objections must receive independent scrutiny; a contested appointment or delegation change remains inactive until resolved. No software or AI ranking may determine member selection, and no reviewer may expand their own authority. An administrator or organization owner cannot gain case authority by assigning a technical role.

## 2. Proposed user journeys and views

1. **Case inbox:** Search/filter by project, version, required expertise, risk, state and explicit scope. Show access-appropriate summary and why an item requires attention; offer accessible asynchronous participation.
2. **Case detail:** Display exact revision, requested decision, intended human benefit, evidence provenance, rights/risks, findings and authorized reviewer. Separate source evidence access from the sanitized case record.
3. **Reviewer workspace:** Verify eligibility before claiming and again before submitting any consequential transition. Support disclosure/recusal, independent requests, recorded objections, evidence checks and reasoned findings. AI output is marked unverified until reviewed.
4. **Decision record:** Record the eligible human actor, mandate, exact revision, evidence/verification references, rationale, uncertainties, decision, conditions, objections, corrective owner and relevant dates. Distinguish an advisory decision from expressly delegated internal authority. Show conditions as unmet until independently verified as required.
5. **Appeal/correction:** Accessible concerns and appeals with protected intake; assign an independent eligible member uninvolved in the original contested decision, record reasons and the relation to the prior decision.
6. **Governance and audit:** View approved membership/authority, scope and expiry, conflicts, audit history, publication approval and follow-up. Use non-sensitive metadata by default. No automatic publication.

## 3. Conceptual records (provider-neutral)

Stable opaque identifiers must not embed private names, contact data or provider-specific usernames. Separate confidential evidence, identity mapping and public summaries; reference them only when authorized.

| Record | Required logical fields |
| --- | --- |
| MemberDelegation | member_id, verified linked human principal, confirmed HCC membership reference, approved appointment and consent reference, competence domains, delegated decision types and limits, effective/expiry/revocation and contested status, conflict disclosures, selection rationale reference, independent scrutiny/resolution reference when required, approving governance reference |
| ReviewCase | case_id, source project and exact immutable revision, authorized requester, scope, affected groups, requested decision, risk flags, governance policy revision, evidence references, state and version |
| EvidenceReference | evidence_id, source/provenance, artifact/revision integrity reference, verification status and independent audit reference, permitted access, classification, retention reference; no raw sensitive evidence in Git |
| ReviewRecord | reviewer, membership/delegation snapshot, independence and scope checks, evidence/verifications, findings, uncertainty, harm/rights assessment, objections, rationale |
| Decision | decision_id, case/version/revision, human actor and authorization snapshot, disposition, advisory/binding scope, rationale, conditions, references, issued time, predecessor/superseding relationship |
| Condition / FollowUp | condition_id, decision reference, responsible owner or system reference, criterion, evidence of verification, status; outcome review reference separately |
| Appeal | appeal_id, contested decision/version, protected concern reference, original participants, independent eligibility check, status, reasoned outcome and linked correction |
| AuditEvent | event_id, event type, actor/type, case/version, authorization and policy references, time, trace identifier, integrity metadata and safe change reference |
| Publication | versioned sanitized summary, lawful authority and review reference, clearance status, authorized audience and correction reference |

## 4. Logical state and transition rules

Case lifecycle: `submitted → eligibility_check → assigned → reviewing → decision_recorded → follow_up → closed`. At any appropriate step a case may be `deferred`, `independent_review_required`, or `disputed`; these are non-approving states. Returned evidence or correction reopens the relevant assessment against its exact revision. Material revision changes require new review; never reuse approval against different artifacts.

Allowed dispositions: **approved**, **conditional approval**, **correction required**, **deferred — insufficient evidence/authority**, **withhold recommendation or expressly delegated decision**. Conditional approval is not authorized release; all conditions and applicable gates remain independently verifiable. By default, decisions are advisory.

An ordinary case claim and decision require human authentication, active appointment, effective relevant delegation, competence, absence of material conflict, authorized evidence access and recorded review. Your own project or contribution cannot be self-approved. Recheck authorization at write time; denial, revocation, expired or contested delegation, pending unresolved selection conflict or missing evidence does not become approval. The state of a material appointment or mandate objection must be independently resolved before the corresponding authority is applied.

For serious safety or rights risk, credible conflict, material dispute or missing competence, hold approval until independent specialist review and an approved escalation path resolve applicable concerns. The software must never let a single reviewer or founder override unresolved serious harm. Material conflicting judgments cannot be resolved by speed, rank or numerical vote. Preserve the dispute and route to an uninvolved qualified reviewer. If none is available, defer without automatic approval.

An appeal must be handled by a qualified independent non-conflicted human member who did not participate in the contested decision. No substitute AI, original participant or founder override. If no eligible reviewer exists, hold the disputed authorization and defer pending the approved independent process. Keep versioned correction links and safe original history; lawfully redact or remove protected data where necessary.

## 5. Integration and trust contracts (conceptual)

- **NextID / NextRole:** stable human/workload principal, authenticated identity and access policy; do not derive Council appointment or mandate from group membership alone.
- **NextResult:** evidence of actual outcomes, baselines, uncertainty, rights and harms; do not replace with counts or approval scores.
- **NextAudit / NextLog:** independent exact-revision integrity verification and tamper-evident event records. The producing actor cannot certify its own evidence.
- **NextStorage:** protected evidence access and lifecycle. Avoid copying raw evidence into case logs or Git; use scoped references with verified rights.
- **NextProject / NextTask:** linked remediation and outcome follow-up, not automatic creation or release of work without authorization.
- **NextVoice:** accessible concerns and affected-person feedback under consent and confidentiality. **NextVote:** separate approved consultation only; not a required Council vote.
- **NextDeveloper / NextCode:** exact delivered revision, independently reviewed technical evidence; no authority to self-approve.

Integration endpoints and identity providers are not selected or implemented. Prefer explicit contracts and test adapters. Reject stale version tokens, forged evidence, replayed decisions and scope mismatch; use optimistic concurrency/atomic writes so concurrent actions cannot silently overwrite decisions or bypass disputes. Record every consequential allowed or denied transition with minimum necessary safe metadata. The service must fail closed if governing policy or necessary authority/evidence cannot be verified.

## 6. Privacy, accessibility, and non-goals

Least privilege and record-level authorization; protected intake and evidence, encrypted transport/storage where applicable, retention and access review before any real data. Never commit raw confidential evidence, secrets, personal data or vulnerability details to Git; do not send sensitive case data to AI tools without authorized processing controls. Public release requires distinct human clearance and correction process.

Accessible asynchronous review, keyboard support, clear plain-language reasons/conditions and localizable messages; language interpretation must preserve the human's intended decision. English is canonical for specifications. No automated ranking or grading people. No claim of actual benefit based on review throughput.

## 7. Implementation gate

First review this document and [synthetic pilot test design](SYNTHETIC-PILOT.md). Establish approved institutional rules, actual authorized human appointments, secure access, accountability and independent protected evidence arrangements before real use. No source code, live identity, sensitive data ingestion, binding gate, deployment, spending or production access is authorized by this document. Future technology choices require dependency, licensing, security and privacy review.
