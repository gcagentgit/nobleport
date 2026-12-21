<h1 style="font-family: DejaVu Sans;">Weekly Progress Report: Haven’t.ai Construction Operations Manager Sub-Agent</h1>

| Report field | Value |
| :--- | :--- |
| Report date | December 21, 2026 |
| Reporting period | December 15–21, 2026 |
| Report ID | WPR-2026-12-21 |
| Prepared by | Haven't.ai Construction Operations Manager Sub-Agent |
| Prepared at | December 21, 2026, 14:12 UTC (consolidated 14:12 UTC) |
| Distribution | NoblePort Executive Team, Project Managers, Field Supervisors |
| Report classification | Operational-control report with delivery-activity update and control-loop escalation |
| Human review | Not reviewed or approved by a human as of this report |
| Repository record | `reports/weekly/weekly_progress_report_2026-12-21.md` |
| Prior report | WPR-2026-12-14, 7 days prior |

> **Report status: limited assurance.** This report separates three evidence classes: **VERIFIED** (a dated check executed for this report), **HISTORICAL** (a dated repository baseline that has not been refreshed), and **UNAVAILABLE** (no dated source exists). No historical value is presented as a current-week actual. The weekly cadence held for a third consecutive cycle, and the repository received its first substantive code commit since November 13, but none of the eight acceptance criteria set on December 14 was met beyond the procedural CI-and-endpoint item, and the December 17 and December 18 deadlines passed without a recorded response.

### Report at a glance

| Dimension | Status on December 21, 2026 |
| :--- | :--- |
| Platform verification | 31 of 31 tests passed on `main`; 50 of 50 passed on the PR #6 branch (including 15 subtests); 3 of 3 runtime endpoints returned HTTP 200 |
| Delivery activity | 1 commit on a feature branch (Dec 19), 0 on `main`; 1 new draft PR (#6) with passing CI; 3 older pull requests still open and undecided |
| Portfolio data | 189 days old (the prior report's "175" was a 7-day-late count; see Section 2.5); project and financial performance not rated for this week |
| Permit data | 274 days old and simulated; permit P-1034 has had no disposition for 186 days |
| Control follow-through | 1 of 8 substantive acceptance criteria from December 14 met; 0 of 12 recommendations tracked as issues; December 17 and 18 deadlines missed |
| Reporting cadence | Third consecutive on-time report (7-day interval); 8 of 11 intervals at the 7-day standard |
| Next report | December 28, 2026 |

## Data provenance and freshness

| Data class | Latest available source | As-of date | Age on Dec 21 | Evidence class | Use in this report |
| :--- | :--- | :--- | ---: | :--- | :--- |
| Supervisor runtime contract | Local boot of `app.api.app:app` v0.1.0; three endpoint checks | Dec 21, 2026 | 0 days | VERIFIED | System performance section only; not production telemetry |
| Test suite | `pytest -q` on `main` and on the PR #6 branch | Dec 21, 2026 | 0 days | VERIFIED | Code integrity KPI |
| Repository state | `git log --all`; 23 commits on `main`, 28 across all refs; last commit `1f30ed9` (Dec 14) on `main`, `b1bdc3b` (Dec 19) on a feature branch | Dec 19, 2026 | 2 days | VERIFIED | Delivery activity |
| CI pipeline | GitHub Actions, 15 most recent runs; last run Dec 19 | Dec 19, 2026 | 2 days | VERIFIED | CI success and cadence KPI |
| Pull-request state | `gh pr view` for PRs #2, #3, #4, #5, and #6 | Dec 21, 2026 | 0 days | VERIFIED | Delivery-pipeline assessment |
| Stephanie.ai scorecard work | PR #6 body, register, and provenance verifier | Dec 19, 2026 | 2 days | VERIFIED (staged code) / STAGED (metric claims) | Delivery-activity assessment only; no LIVE metric claims |
| Revenue-ledger design | PR #5 merge and SQL migration | Nov 14, 2026 | 37 days | VERIFIED | Control design only; no ledger values |
| Revenue-ledger values | Supabase revenue project; Stripe read-only API | Not reachable | N/A | UNAVAILABLE | Financial metrics not rated |
| Portfolio project and finance baseline | Weekly report dated June 22, carried in July 20 report | June 22, 2026 | 182 days | HISTORICAL | Baseline only; refresh required |
| Project permit register | Weekly report dated June 22 | June 22, 2026 | 182 days | HISTORICAL | Baseline only; not authority-confirmed |
| Permit monitor dataset | `reports/permits/permits_2026-03-22.json` | Mar 22, 2026 | 274 days | HISTORICAL / SIMULATED | Demonstration analytics only |
| Safety, quality, and RFI records | No dated source located | Not available | N/A | UNAVAILABLE | Not rated |
| Source pack and acceptance evidence | No dated source located | Not available | N/A | UNAVAILABLE | Control follow-through not evidenced |

Seven data classes are current (0–37 days), up from six last week, because the December 19 scorecard work adds a verifiable source. Those current classes still describe the platform and its delivery process, not the projects. The business-critical classes are 182–274 days old, and three classes remain unavailable. Only the platform layer can be rated from current evidence; every construction-operations conclusion in this report is therefore either historical or explicitly unrated. Figure 1 shows the split, the December 14 acceptance-criteria scorecard, and the reporting cadence.

![Figure 1. Reporting health on December 21, 2026. Panel A shows the age of each reporting source against a 7-day freshness standard; panel B scores the eight acceptance criteria set on December 14; panel C shows the 2026 weekly report cadence and its gaps.](assets/reporting_health_2026-12-21.png)

*Figure 1. Panel A: age of each reporting source on December 21, 2026, against a 7-day freshness standard. Panel B: status of the eight acceptance criteria set in WPR-2026-12-14. Panel C: weekly report cadence in 2026, with the 7-day standard applied to each interval. Sources: git history, GitHub Actions, GitHub pull-request state, local test runs, runtime endpoints, and repository datasets.*

---

## 1. Executive Summary

The week ending December 21, 2026 is the third consecutive on-time reporting cycle since the cadence was restored on December 7, and it is the first week since November 13 in which the repository received substantive code. On December 19 a new branch, `feat/stephanie-scorecard-v01-expanded-coverage`, received commit `b1bdc3b`, which adds a staged Stephanie.ai evaluation scorecard, an expanded contract test suite, and a SHA-256 run-provenance schema; draft PR #6 followed minutes later and passed CI. The platform itself remained stable: 31 of 31 tests pass on `main`, 50 of 50 pass on the PR branch, and all three runtime endpoints returned HTTP 200.

The construction-operations layer still did not move. There were no commits to `main`, no project update, no job-cost or cash export, no safety or quality record, no permit disposition, and no source pack. Every operational measure in this report is exactly seven days older than it was in WPR-2026-12-14, except that the prior report's ages are now shown to have been undercounted by seven days (Section 2.5).

The central finding is that the control loop is still open, and the calendar has now overtaken the commitments. WPR-2026-12-14 set eight acceptance criteria with December 17 and 18 deadlines and twelve recommendations. As of this report, only criterion 6 — the CI run and endpoint snapshots for this report — is met, and it is procedural. The P-1034 permit disposition (due December 17), the source pack, Project Alpha closeout evidence, the permit-data decision, and merge-or-close decisions for PRs #2–#4 (all due December 18) have no recorded response. Zero GitHub issues exist, so none of the twelve recommendations has an owner of record. A recommendation that has now missed its date in two consecutive reports is not a pending action; it is an undecided one.

The new scorecard work is a genuine delivery achievement, but it does not change the operations rating. It is Stephanie.ai platform evaluation tooling with an explicit human-approval gate and zero LIVE metric claims; it contains no construction, financial, permit, or safety data. Its value to this program is architectural: the run-provenance verifier is the same pattern — tamper-evident receipts, hash-only on-chain commitments, and project data kept off-chain — that a permit-disposition or closeout-evidence trail would need. That pattern is not yet applied to any operations record.

The platform is still not the constraint. The constraint is operating discipline: source-pack delivery, permit follow-up, closeout evidence, credential repair, and human decisions on pull requests. A green platform does not imply healthy projects, healthy cash flow, or compliant permits; it means the tooling that should record those outcomes is functioning.

| Achievement | Evidence | Significance |
| :--- | :--- | :--- |
| Reporting cadence sustained | Reports dated Dec 7, Dec 14, and Dec 21, each 7 days apart | Third consecutive on-time cycle; 8 of 11 intervals at the 7-day standard since February |
| Delivery activity resumed | Commit `b1bdc3b` (Dec 19, +918/−0, 6 files); CI run 50500208484 succeeded | First substantive code since November 13 (38 days); first code-verification CI run since November 14 (37 days) [17] |
| Staged evaluation framework added | 19 new tests (3 baseline, 14 ExpandedCoverage, 2 provenance); 50 of 50 pass on the branch including subtests | Adds verifiable test coverage without modifying existing modules |
| Provenance control design | `verify_live_metric_provenance()` requires LIVE tier, `pii_redacted=true`, `project_data_offchain=true`, and a matching SHA-256 receipt digest | Tamper-evident evidence pattern usable for future permit and closeout records [19] [20] |
| Human-authority boundary preserved | Register lists 5 STAGED metrics with null values; owner "Michael F. O'Rourke (Human Approval Authority)"; PR body gates LIVE promotion on `attestation.approval_status == "APPROVED"` | No metric is claimed as measured or live without a human-approved receipt [18] |
| Platform stability confirmed | 31 passed, 0 failed, 1 warning, 0.90 s on `main`; `/health`, `/ready`, and `/metrics/gates` each HTTP 200 | No regression from the December 14 verification |
| Acceptance criteria made auditable | All eight December 14 criteria reviewed against dated evidence | Converts prior commitments into a scorecard rather than an assumption (Figure 1, panel B) |

### Overall system performance

| Domain | Evidence on Dec 21 | Rating |
| :--- | :--- | :--- |
| Code integrity | 31 of 31 tests pass on `main`; 50 of 50 on PR #6 branch; CI last 15 runs all successful | **GREEN** |
| Runtime contract | 3 of 3 endpoints HTTP 200; database reachable; Redis disabled locally | **GREEN** (local verification only) |
| Delivery pipeline | First substantive commit and code-verification CI run in 38 days (PR #6); 0 commits to `main`; three older PRs 153–226 days with no decision | **AMBER**, improving |
| Production operations | No production health, readiness, or telemetry export | **UNRATED** |
| Project delivery | Five-project baseline dated June 22 (182 days) | **UNRATED** |
| Financial performance | June 22 baseline only; Stripe key invalid; revenue-ledger values inaccessible | **UNRATED** |
| Permit compliance | June 22 register; March 22 simulated dataset; P-1034 unresolved 186 days | **UNRATED** |
| Reporting cadence | 3 consecutive on-time reports; 8 of 11 intervals at 7 days | **GREEN** for the current cycle; **AMBER** for the 21-week record |
| Control follow-through | 1 of 8 acceptance criteria met (procedural); December 17–18 deadlines missed; 0 tracked issues | **RED** |

The overall rating remains **green at the platform layer, improving at the delivery layer, unrated at the operations layer, and red at the control-follow-through layer**. The improvement in the delivery layer is real but narrow: it is one draft change to Stephanie.ai evaluation tooling on a branch, not a change to how construction work is recorded.

### Week in review

| Activity | Count | Note |
| :--- | ---: | :--- |
| Commits to `main` | 0 | Last commit December 14 (`1f30ed9`) |
| Commits to feature branches | 1 | `b1bdc3b` on December 19, not merged |
| Pull requests opened | 1 | Draft PR #6 on December 19 |
| Pull requests merged or closed | 0 | Last merge November 14 (PR #5); four open |
| CI workflow runs | 1 | Run 50500208484 (PR #6) on December 19, successful; this report's push runs follow publication |
| Tests executed (local) | 31 on `main`; 50 on PR #6 branch | 31 passed and 50 passed, 0 failed |
| Runtime endpoint checks | 3 | 3 of 3 returned HTTP 200 |
| Weekly reports published | 1 | This report; third consecutive on-time cycle |
| Permit datasets refreshed | 0 | Latest dataset March 22 |
| New project, finance, safety, or quality records | 0 | No dated source located |
| Source packs received | 0 | December 18 due date passed |
| GitHub issues opened or closed | 0 | Twelve December 14 recommendations remain untracked |
| Acceptance criteria met | 1 of 8 (criterion 6, procedural) | See Section 6.3 |

---

## 2. Project Planning and Execution

### 2.1 Portfolio status — historical baseline

The table below reproduces the last recorded portfolio snapshot. It is a **June 22, 2026 planning baseline**, repeated in the July 20 report, and has not been updated for 182 days. It is useful for prioritizing follow-up, not for declaring current schedule or cost status. [2] [3]

| Project | ID | Last recorded phase | % complete | Last recorded schedule variance | Last recorded cost variance | Days since update | Required current-week confirmation |
| :--- | :--- | :--- | ---: | :--- | :--- | ---: | :--- |
| Project Alpha | A-001 | Closeout | 99% | 4 days ahead of baseline | +0.4% | 182 | Certificate of occupancy, client acceptance, punch-list balance, final account, handover archive |
| Project Bravo | B-002 | On Track | 85% | 2 days ahead of baseline | -0.2% | 182 | Finish-work progress, material availability, forecast completion date |
| Project Delta | D-004 | On Track | 55% | 1 day ahead of baseline | -0.4% | 182 | Framing progress, approved changes, remaining contingency |
| Project Echo | E-005 | On Track | 30% | On baseline | +0.1% | 182 | Resolution of the prior coordination risk and current critical-path status |
| Project Foxtrot | F-006 | Initiation | 10% | On baseline | 0.0% | 182 | Mobilization, foundation readiness, permit prerequisites |

Because all five rows are 182 days old, portfolio-level percent complete, schedule variance, and cost variance are **not rated** for December 15–21. A single project update older than the reporting period is a data-quality exception; five of five is a portfolio-level control gap. The absence of an update is not evidence that a project is behind; it is evidence that the organization cannot say whether it is ahead or behind. Six months into the June 22 baseline, any of these projects could plausibly have finished, slipped, or changed scope, and the record cannot distinguish between those outcomes.

### 2.2 Delivery pipeline — current repository evidence

Unlike the project portfolio, the software delivery pipeline has current, verifiable state. This week it shows its first movement in 38 days: a new branch, a new draft pull request, and a passing CI run. It also shows that the three older pull requests passed their December 18 decision deadline without a decision.

| Item | State | Opened | Age on Dec 21 | Mergeability and checks | Evidence | Next decision |
| :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| PR #6 — staged Stephanie.ai scorecard v0.1 | Draft | Dec 19, 2026 | 2 days | `MERGEABLE` / `CLEAN`; build `SUCCESS`; three neutral Cloudflare Pages checks; no review decision | 19 new tests pass locally and in CI; 3 reconciliation gates listed in the body [17] | Owner to name a reviewer, resolve or defer the three reconciliation gates, and set a merge-or-close date |
| PR #5 — construction revenue ledger | Merged | Nov 13, 2026 | 38 days since merge | Merge commit `93f9701`; CI success | Revenue controls merged; no ledger values exported [16] | Verify production configuration and establish a ledger export for reporting |
| PR #4 — canonical governance checker | Open | Jul 21, 2026 | 153 days | `MERGEABLE` / `CLEAN`; governance check `SUCCESS`; build `SUCCESS`; no review decision | The gate that the PR itself describes now passes, yet the PR remains open [12] | Reconcile the gate definition and record a merge-or-close decision |
| PR #3 — Hermes channel drivers | Open | Jul 18, 2026 | 156 days | `MERGEABLE` / `CLEAN`; build `SUCCESS`; three neutral Cloudflare checks; no review decision | CI success on the pull request [15] | Review, merge, or close with a recorded rationale |
| PR #2 — Stephanie.ai voice launch gate | Draft | May 9, 2026 | 226 days | `MERGEABLE` / `CLEAN`; build `SUCCESS`; no review decision | Draft state [14] | Confirm scope and owner, or close |

**PR #6 content assessment.** PR #6 is an append-only addition of six files: `eval/__init__.py`, `eval/scorecard.py`, `eval/scorecard_register.json`, `eval/provenance.py`, `tests/test_scorecard.py`, and `schemas/stephanie_run_provenance.schema.json` (918 additions, 0 deletions, no existing module modified). The register holds five STAGED Stephanie.ai metrics — time to first token (p50), end-to-end latency (p95), output token throughput, request error rate, and inference cost per 1M output tokens — each with null value and null provenance. The verifier rejects any LIVE promotion unless the metric tier is `LIVE`, the receipt's privacy boundary asserts `pii_redacted=true` and `project_data_offchain=true`, the receipt digest matches its canonical payload, and the metric's recorded digest matches the receipt. The PR body is explicit that the original `scorecard.py` and `scorecard_register.json` were unavailable while reconciling, so the implementation is **contract-derived**, labeled `Mixed-Staged`, and gated behind three reconciliation items before it can leave draft. This is the correct posture: the work is visible, tested, and labeled as staged rather than claimed as measured.

The delivery-pipeline conclusion is therefore mixed. New work is flowing and is governed well at the commit level. Decision-making on older work is not flowing at all: PRs #2, #3, and #4 are green and were due for a merge-or-close decision on December 18. With four open PRs, the repository now holds more undecided change than it did last week, because the new PR was added without resolving any of the old ones.

### 2.3 Execution controls

| Execution-control item | Current-week evidence | Status | Required owner action |
| :--- | :--- | :--- | :--- |
| Schedule update | No dated schedule export located | Not rated | Publish a current look-ahead and critical-path variance for each active project |
| Cost-to-complete update | No dated job-cost or forecast-at-completion export located | Not rated | Reconcile committed cost, change orders, contingency, and forecast margin |
| Risk and constraint register | No dated risk or RFI register located | Not rated | Record each constraint with an accountable owner and due date |
| Resource plan | No dated labor, equipment, or procurement plan located | Not rated | Validate crew loading and long-lead procurement against the current schedule |
| Year-end schedule hold | No dated notice of holiday shutdowns, crew availability, or inspection calendars located | Not rated | Confirm which projects will run December 24–January 1 and which inspections can be scheduled before December 31 |

The final row is new for this report. The next reporting date, December 28, falls inside the year-end holiday week, and many municipal inspection offices in Massachusetts run reduced hours or close between December 24 and January 1. If Project Alpha's closeout inspections or Project Echo's P-1034 review depend on jurisdiction activity, those windows should be scheduled now rather than discovered in January.

### 2.4 Portfolio and permit continuity

Two project identities and five earlier permits still have no recorded disposition between the March 23 and June 22 reporting periods. These are data-integrity questions, not performance conclusions, but they affect portfolio counts, trend comparisons, and permit compliance rates. [13]

| Identity | March 23 record | June 22 record | Disposition as of Dec 21 |
| :--- | :--- | :--- | :--- |
| Project Golf | G-007, initiated, 5% complete | Not listed | Not recorded |
| Project Echo | Not listed | E-005, on track, 30% complete | Not recorded |
| P-1023, P-1024, P-1026, P-1027, P-1028 | Approved | Not listed | Not recorded |

Project Golf's disappearance and Project Echo's appearance may reflect a closeout, a rename, a merger, or a new award; no record establishes which. The five earlier permits may be closed, expired, superseded, or omitted. Until reconciled, portfolio and permit counts should be treated as identity-inconsistent across periods.

### 2.5 Week-over-week movement

The most informative comparison is not between projects but between reports. Every operational measure aged exactly seven days, and none advanced. This week also corrects a counting error carried in the two prior reports.

| Measure | Dec 14 value (as reported) | Dec 21 value | Change | Interpretation |
| :--- | ---: | ---: | ---: | :--- |
| Portfolio baseline age | 175 days (reported) | 182 days | +7 | No refresh. True Dec 14 age was also 182 days (June 22 to December 14); the "175" in the December 7 and December 14 reports was understated by seven days |
| Project permit register age | 175 days (reported) | 182 days | +7 | No refresh; same correction applies |
| Permit monitor dataset age | 267 days (reported) | 274 days | +7 | No refresh. True Dec 14 age was 267 days; this count was correct |
| P-1034 days since submission | 179 days | 186 days | +7 | No disposition. True Dec 14 value was 179 days; correct |
| Project Alpha closeout age | 175 days (reported) | 182 days | +7 | No evidence |
| Project Charlie closeout age | 266 days | 273 days | +7 | No evidence |
| Maximum open PR age | 219 days | 226 days | +7 | No decision |
| Open pull requests | 3 | 4 | +1 | PR #6 added; none resolved |
| Days since last non-report commit to `main` | 31 days | 38 days | +7 | No substantive change on `main` since November 13 |
| Days since last code-verification CI run | 30 days | 37 days (on `main`); 2 days (PR #6) | +7 / new | First verification of new code since November 14 |
| Weekly reports in the last 21 weeks | 2 | 3 | +1 | Cadence sustained |
| Substantive acceptance criteria met | 0 of 5 (Dec 7 criteria) | 1 of 8 (Dec 14 criteria, procedural) | — | No substantive follow-through |

The audit correction matters for one reason: the June 22 baseline was 175 days old on December 7 and December 14, not 168 and 175. The undercount did not change any rating, because every value remained far outside the 7-day standard, but it shows that even the report's own arithmetic needs a check. It has now been corrected, and the June 22 baseline has been unrefreshed for a full six months.

The uniformity remains the finding, with one exception: the delivery pipeline moved (one branch, one PR, one CI run). The report count is the only other measure that moved in the intended direction. Every business, control, and decision measure either aged or stayed at zero.

---

## 3. Financial Management

### 3.1 Portfolio financial baseline

The figures below preserve the last recorded financial baseline and separate it from the unverified current week. At the June 22 source date, the recorded margin exceeded the 16% target by 7.0 percentage points, positive cash flow exceeded the \$1.5M target by \$1.1M, and cost variance was 1.8 percentage points inside the 2.0% threshold. Those calculations describe June 22 only. [2] [3]

| Financial metric | Stated target | Last recorded value (June 22) | Variance to target at source date | Current-week actual | Control status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Portfolio profit margin | 16.0% | 23.0% | +7.0 percentage points | Not available | Historical baseline; 182 days old |
| Positive cash flow | > \$1.5M | +\$2.6M | +\$1.1M | Not available | Historical baseline; 182 days old |
| Portfolio cost variance | < 2.0% | 0.2% | 1.8 points within tolerance | Not available | Historical baseline; 182 days old |
| Milestone billing accuracy | 98% | No June 22 value recorded | N/A | Not available | Not rated; source feed required |
| Accounts receivable aging | Current-age buckets | No dated aging report located | N/A | Not available | Not rated; source feed required |
| Committed-cost coverage | 100% of commitments reconciled | No dated commitment register located | N/A | Not available | Not rated; source feed required |

At the baseline date, three of the six financial controls — milestone billing accuracy, accounts receivable aging, and committed-cost coverage — had no recorded value. No current-week value exists for any of the six controls. A six-month-old cash-flow surplus should not be read as a current cash position, especially at year end when progress billings, retainage releases, subcontractor pay applications, and payroll tax deadlines concentrate.

### 3.2 Revenue-ledger controls

PR #5 introduced a construction-only revenue rail with database-enforced controls. The controls are verified in the migration and design documentation; they were not exercised by live transactions in this reporting week, and the merge is now 38 days old. The new PR #6 provenance work is relevant to this section only as a pattern; it does not touch the revenue schema. [8] [9]

| Control | Requirement | Implementation evidence | Status |
| :--- | :--- | :--- | :--- |
| Massachusetts HIC deposit cap | Total deposits may not exceed the greater of one-third of contract price or special-order materials cost (M.G.L. c.142A §2(a)(6)) | Trigger function in the revenue migration | Implemented; not exercised |
| Human approval gate | One or two distinct human approvals required before `approved` or `invoiced`; approvers ending in `.ai` are rejected | Approval trigger and count check in the migration | Implemented; not exercised |
| Final-payment protection | Final payment blocked until completion is confirmed by both owner and contractor | Final-milestone status check | Implemented; not exercised |
| Stripe webhook integrity | Signature verified; missing or invalid signatures fail closed with HTTP 400 | `stripe-webhook` edge function and pipeline documentation | Implemented; not exercised |
| Audit chain | Every milestone, approval, and Stripe event appended to a SHA-256 hash chain; `verify_audit_chain()` available | `revenue.audit_events` and verification function | Implemented; not exercised |
| Reporting view | Contract value, invoiced, collected, awaiting approval, and open invoices | `revenue.dashboard` view | Defined; no data exported |
| Stripe webhook idempotency | Duplicate Stripe events are stored once; each event ID is the primary key and a repeat returns "duplicate" | `revenue.stripe_events` primary key and `ingest_stripe_event` function | Implemented; test mode only |
| Data isolation | Revenue schema is service-role only; RLS is enabled and anon/authenticated access is revoked | Grants and revokes in the migration | Implemented |
| Live-mode readiness | Live webhook endpoint and live restricted key are configured only with explicit approval | `REVENUE_PIPELINE.md` go-live section | Pending; not configured |
| Test-data cleanup | Remove test job `TEST-0001` before any live operation | `REVENUE_PIPELINE.md` go-live section | Pending |
| Ledger export | A dated report of contract value, invoiced, collected, and open invoices | No export located | Not available; revenue project unreachable |

### 3.3 Financial reporting access

No revenue-ledger values were available for this report. The access condition is unchanged from December 7 and December 14, but this week's check added a diagnostic that changes the recommended fix.

| Access path | Check performed | Result on Dec 21 | Consequence |
| :--- | :--- | :--- | :--- |
| Stripe balance and invoices | Read-only `GET /v1/balance` and `GET /v1/invoices` | HTTP 401 on both; message "Invalid API Key provided: fb659ead…3649" | Cash, billing, and payment status cannot be reported |
| Stripe credential format | Prefix inspection of the configured credential | Prefix `fb659ead`; no standard Stripe prefix (`sk_test_`, `sk_live_`, `rk_test_`, `rk_live_`, or `pk_`) | The configured value does not appear to be a Stripe API key at all; it is likely a different service's token or a corrupted value, so the fix is credential provisioning rather than key renewal |
| Supabase project listing | Session connector `list_projects` | Only `nobleport-command` (ref `bjotslibzvdtxnccrbpq`, us-east-1), status `INACTIVE`, created October 19, 2026 | Revenue schema and ledger values cannot be reached |
| Revenue-ledger export | Repository and connector search | No export located | Contract value, invoiced, collected, approvals, and open invoices are all unavailable |
| Portfolio finance baseline | Repository report dated June 22 | 182 days old | Historical context only; not a current actual |

Consequently, contract value, invoiced amount, collected amount, approvals awaiting action, open invoices, and payment status are all **NOT AVAILABLE**, and no financial conclusion should be drawn from the June 22 baseline beyond its value as history. Two prior reports recommended "restoring" read-only access, which implied an expired or rotated key. The prefix check suggests the environment holds a non-Stripe value entirely. The immediate financial recommendation is for the Finance Systems Lead to provision a valid read-only restricted key (a `rk_` test-mode key is sufficient for reporting validation), confirm the revenue project reference `iugtaainttnnbawnvfpl` or its successor, and issue a dated portfolio forecast that reconciles job-cost detail to general-ledger cash, accounts payable, accounts receivable, unbilled revenue, approved and pending change orders, contingencies, and retainage. Each material variance should carry a management explanation.

### 3.4 Financial control conclusion

The financial layer cannot be rated for the week. The 23.0% margin, \$2.6M positive cash flow, and 0.2% cost variance are historical facts about June 22, not current performance. The revenue ledger remains a control-design achievement, but 38 days after merge it has produced no reportable value, no live transaction, and no export. A ledger that cannot be read is not yet a financial control; it is a control waiting to be connected.

---

## 4. Project Monitoring and Communication

### 4.1 Runtime verification

The supervisor described in the repository README was started locally on December 21 and its three operational endpoints were queried. [10] This verifies the contract of the service; it does not verify production availability, production data, or production traffic.

| Check | Response | Interpretation |
| :--- | :--- | :--- |
| `GET /health` | HTTP 200; `{"status":"ok","version":"0.1.0","checkpoint_backend":"database_url is not postgres"}` | Process healthy; the project checkpointer is in use because `DATABASE_URL` is not a Postgres URL. This is a local configuration, not the production configuration. |
| `GET /ready` | HTTP 200; `{"ready":true,"db":true,"redis":null,"detail":{"redis":"not configured (REDIS_URL unset) — skipping check"}}` | Database reachable; Redis event bus disabled. Event publishing is therefore inactive in this instance. |
| `GET /metrics/gates` | HTTP 200; `{"metrics":{}}` | Endpoint contract works, but the sample count is zero in the local database. This confirms instrumentation exists; it is not evidence of production latency or traffic. |

The responses are identical to December 14 in structure and values. That is consistent with a stable contract, and it is also a reminder that no production instance has been observed in any of the three restored reports.

### 4.2 Delivery and operational monitoring

| Monitoring control | Expected evidence | Current-week status | Recommended cadence |
| :--- | :--- | :--- | :--- |
| CI on `main` | Dated workflow run and conclusion | No code-verification run on `main` December 15–21; PR #6 run 50500208484 succeeded December 19; last `main` run December 14 [11] | At least one code-verification run per week, including the weekly report commit |
| Scheduled verification | Workflow with a `schedule` trigger | Workflow triggers only on `push` to `main` and `pull_request` to `main`; no scheduled trigger exists | Add a weekly scheduled run that captures `/health`, `/ready`, and `/metrics/gates` |
| Pull-request review | Review decision and merge/close record | Four open PRs (#2, #3, #4, #6); no review decision on any; #2–#4 now 153–226 days old | Review every open PR at least monthly; escalate beyond 30 days |
| Issue intake | Open/closed issue register | No issues recorded; twelve December 14 recommendations untracked | Use issues for every corrective action in this report |
| Production telemetry | Dated `/health`, `/ready`, `/metrics/gates` export | Not available | Capture at the start of each reporting day and retain with the weekly report |
| Stakeholder distribution | Dated project summary and recipient log | No recipient log located | Daily exception digest; weekly executive summary |
| RFI management | Open/closed RFI register with aging | No RFI register located | Review unresolved RFIs daily; escalate at the project response target |
| Field exceptions | Safety, quality, schedule, and procurement exception log | No exception log located | Assign one owner, due date, and closure evidence per exception |
| Stephanie.ai oversight and distribution | Dated review, distribution, or acknowledgment record | No dated record located; PR #6 adds metric-level approval-gating design, not an oversight record for this report | Record the oversight and distribution trail with each weekly report |

> **Control standard:** A monitoring capability should not be reported as achieved performance without a dated operational output. The endpoint responses above demonstrate capacity, not production health.

The communication record remains thin and one-way. This report is the only recurring stakeholder artifact in the repository. No distribution list, acknowledgment log, or escalation record exists, and zero GitHub issues were opened for the twelve recommendations in the prior report. One positive development is that PR #6's pull-request body documents its evidence status, reconciliation gates, and approval boundary in the repository itself — the communication standard that the operations side should adopt.

### 4.3 Reporting cadence

The repository contains twelve weekly reports in 2026. The cadence has two material breaks: 91 days between March 23 and June 22, and 133 days between July 27 and December 7. This report sustains the restoration for a third consecutive cycle; it does not erase the missing weeks.

| Report date | Gap since prior report | Status |
| :--- | ---: | :--- |
| February 16, 2026 | — | Published |
| February 23, 2026 | 7 days | Published |
| March 2, 2026 | 7 days | Published |
| March 9, 2026 | 7 days | Published |
| March 16, 2026 | 7 days | Published |
| March 23, 2026 | 7 days | Published |
| June 22, 2026 | 91 days | Published |
| July 20, 2026 | 28 days | Published |
| July 27, 2026 | 7 days | Published |
| December 7, 2026 | 133 days | Published |
| December 14, 2026 | 7 days | Published |
| December 21, 2026 (this report) | 7 days | Published |

The seven-day standard was met in 8 of the 11 intervals that have a predecessor (72.7%). Two intervals — 91 and 133 days — account for the missing cycles. The report count since July 27 is now 3 in 21 weeks (14.3%), up from 10%. The current cycle is on time, but the December 14 recommendation to name a primary publisher, a backup, and a Friday 12:00 ET cut-off has no recorded evidence. All three restored reports have been published on Mondays around 14:15–14:25 UTC (9:15–9:25 ET), so the cut-off is functionally in place but not formally assigned.

---

## 5. PermitStream Compliance

### 5.1 Project permit register — historical baseline

The last recorded project permit register is dated June 22, 2026. It has not been re-verified with any permitting authority for this report. The P-1034 item remains the priority: it was recorded as submitted on June 18 and has had no recorded disposition for 186 days, four days past its December 17 response deadline. [1]

| Permit ID | Project | Permit type | Last status | Last date | Days since event | Verified Dec 21 |
| :--- | :--- | :--- | :--- | :--- | ---: | :--- |
| P-1029 | D-004 | Framing | Approved | Mar 21, 2026 approval | 275 | Not verified |
| P-1030 | F-006 | Building | Approved | Apr 10, 2026 approval | 255 | Not verified |
| P-1031 | E-005 | Foundation | Approved | Apr 15, 2026 approval | 250 | Not verified |
| P-1032 | B-002 | Electrical Final | Approved | May 20, 2026 approval | 215 | Not verified |
| P-1033 | D-004 | Mechanical | Approved | Jun 5, 2026 approval | 199 | Not verified |
| P-1034 | E-005 | Framing | Submitted | Jun 18, 2026 submission | 186 | **Priority: obtain disposition** |

At the last record the register contained five approved permits and one submitted permit; no rejected or expired permit was recorded. Expiration dates, conditions, inspection results, and revision history were not tracked, so the register cannot support a full compliance determination even if refreshed. P-1034 has now been the top permit exception for three consecutive reports (172 days on December 7, 179 days on December 14, 186 days on December 21). Permit P-1032 is an electrical final for Project Bravo at 85% complete, and P-1029 is a framing approval for Project Delta; if either project advanced as planned in June, it would likely have required additional inspections or a certificate of occupancy in the second half of 2026, none of which is on record.

### 5.2 Permit monitor snapshot — demonstration analytics

The repository's latest monitor dataset contains 145 records with a stated construction valuation of \$158,209,185. The generating script explicitly creates **simulated permit data** using deterministic pseudo-random values seeded by municipality and date; it is not a municipal feed. The analytics below describe that dataset only and must not be used to certify compliance, market opportunity, or financial exposure. Values are unchanged from December 14 except the age. [5] [7]

| Metric | Value | Basis |
| :--- | ---: | :--- |
| Snapshot date | March 22, 2026 | Dataset header |
| Age on December 21 | 274 days | Calculation |
| Stored permit records | 145 | Dataset count |
| Stated construction valuation | \$158,209,185 | Sum of record valuations |
| Mean valuation per record | \$1,091,098 | Calculation |
| Median valuation per record | \$1,002,554 | Calculation |
| Maximum single valuation | \$3,068,908 | Calculation |
| Records at or above \$1M ("critical") | 73 (50.3%) | Priority threshold in processing script [6] |
| Records between \$500K and \$1M ("high") | 43 (29.7%) | Priority threshold in processing script |
| Strategic permit types | 55 (37.9%) | Strategic type definitions in processing script |
| Municipality coverage | 30 of 34 (88.2%) | Dataset count against roster |
| Municipalities with zero records | Georgetown, Lynn, Marblehead, Salem | Roster comparison |
| Distinct permit types | 20 | Dataset count |
| Records with square footage | 14 of 145 (9.7%) | Non-null `sq_ft` count |
| Records with status "Issued" | 145 of 145 (100%) | Dataset count |

All 145 records still carry an issued date equal to the snapshot date, with only the time varying. That uniformity is consistent with generation at fetch time and is not consistent with a real municipal register, which would normally contain a mix of submitted, under-review, approved, issued, expired, and finaled records. The December 18 decision on whether to isolate this dataset or connect an authoritative feed has passed without a recorded decision.

### 5.3 Data-quality findings

| Finding | Observation | Consequence |
| :--- | :--- | :--- |
| Municipality coverage gap | Georgetown, Lynn, Marblehead, and Salem have zero records | The generator intentionally simulates "realistic gaps"; this is not evidence that those towns issued no permits |
| Square-footage incompleteness | 131 of 145 records (90.3%) have no `sq_ft` value | Valuation-per-square-foot benchmarking is not reliable |
| Uniform status and dates | All records are "Issued" on March 22, 2026; no approval dates | Processing time and first-pass approval rate cannot be computed |
| Synthetic provenance | Deterministic MD5-seeded generation in `scripts/fetch_permits.py` | The dataset cannot support a compliance or market claim |
| No authority cross-reference | Generated permit IDs only; no parcel, assessor, or inspection identifiers | Records cannot be matched to a jurisdiction's official record without manual verification |
| Staleness | Dataset is 274 days old; no refresh in the period | Even as a demonstration, the snapshot no longer describes current conditions |
| Isolation decision overdue | December 18 decision not recorded | The simulated dataset remains in the reporting path and must continue to be excluded manually from every compliance statement |

### 5.4 PermitStream control assessment

| Control | Current assessment | Required remediation |
| :--- | :--- | :--- |
| Current project permit register | Not available; last entry June 22 | Synchronize jurisdiction, permit number, status, submission, approval, expiration, inspection, conditions, and owner data |
| First-pass approval rate | Not available | Calculate only from authority-confirmed submissions and dispositions |
| Processing-time KPI | Not available | Measure from actual submission and authority decision timestamps |
| Disposition tracking | P-1034 has no recorded disposition for 186 days | Obtain the jurisdiction's written disposition and record the date, conditions, and owner; because the December 17 deadline passed, record the escalation path to the jurisdiction |
| Permit data provenance | Synthetic repository dataset identified | Segregate demonstration data from production reports and label every non-authoritative output; the PR #6 run-receipt pattern offers a template for recording each authority response with a digest and date [19] |
| Coverage | 30 of 34 municipalities in a simulated run | Replace with an authoritative feed before reporting coverage as a KPI |

### 5.5 Essex County live permit lane — REPORTED (addendum, 14:20 UTC)

> Evidence class **REPORTED**: the figures below come from the run logs and commit history of the separate Essex permit-monitor workspace (tasks `66Ai8AQqXLBfmcmrk4GmLo` and `UnLF6xTUrsWLLxwxBhh7A2`). That workspace is not part of this repository, and this report did not re-execute its runs. Nothing here is a VERIFIED production figure.

The live lane began sending owner alerts on December 17, 2026, at 18:36 UTC. It is a different data source from the synthetic register and demonstration snapshot in Sections 5.1–5.3 and does not replace them.

| Run date | New permits | HIGH permits | Notes |
| :--- | ---: | ---: | :--- |
| Dec 17 (enablement, 18:36 UTC) | 53 | 4 | Four HIGH DMs and a catch-up digest accepted; state file grew from 834 to 1,623 records |
| Dec 18 (14:15 UTC) | 20 | 5 | All five HIGH were in Lynn: 14 Hathaway St, 2–4 Mount Vernon St, and 150 Lynnway, Unit 609-II |
| Dec 19 (12:49 UTC) | 25 | 0 | Digest built but left `PENDING_SEND` |
| Dec 20 (12:05 UTC) | 0 | 0 | Finalize step exited 0; every digest marked `NONE_DUE` |

The December 18–20 window produced 45 new permits and 5 HIGH alerts, so the four-day total is 98 new permits and 9 HIGH alerts. The December 18 run first removed 48 records already reported on December 17, which avoids duplicate alerts. The latest local commit (`790dc88`) is dated December 20. The workspace has 35 passing tests. Its finalize script refuses to send anything left in `PENDING_SEND`.

Coverage remains partial. Eleven of 34 Essex County municipalities are live: Lynn, Nahant, Georgetown, Groveland, Hamilton, Merrimac, Newbury, Rowley, Topsfield, Wenham, and West Newbury. Twenty-three are `NOT_CONNECTED`, and none failed. Sixteen of the disconnected towns use OpenGov/ViewPoint Cloud portals behind a Turnstile challenge. Lawrence, Middleton, and Salisbury use Citizenserve. Ipswich uses PermitEyes, Lynnfield uses SimpliCITY, and Rockport uses CivicGov. Saugus has no municipal portal. The countywide new-permit count for the week is **UNKNOWN**, not zero. It should not be reported as a county total until the remaining portals are connected.

Three owner decisions have been open since December 17: (1) whether to exclude inspection, certificate-of-occupancy, void, and street-opening permits from the alert stream; (2) who should receive digest email and from which sender address; (3) whether to add Slack, SMS, or webhook channels.

---

## 6. Key Performance Indicators

### 6.1 Business KPIs

The framework remains valid, but current-week actuals must not be inferred from older reports. "Not available" is a control finding, not a zero value.

| Category | KPI | Target | Latest recorded value (June 22) | Current-week actual | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Financial** | Portfolio profit margin | 16.0% | 23.0% | Not available | Data refresh required (182 days) |
| **Financial** | Portfolio cost variance | < 2.0% | 0.2% | Not available | Data refresh required (182 days) |
| **Financial** | Positive cash flow | > \$1.5M | +\$2.6M | Not available | Data refresh required (182 days) |
| **Operational** | Schedule variance | < 5 days | 1.0 day | Not available | Data refresh required (182 days) |
| **Operational** | RFI turnaround time | 48 hours | 28 hours | Not available | Data refresh required (182 days) |
| **Operational** | Permit first-pass approval rate | 95% | 100% | Not available | Requires authority-confirmed dataset |
| **Safety** | Lost Time Injury Frequency Rate | < 0.5 | 0.05 | Not available | Safety log and labor-hours source required |
| **Safety** | Safety inspection compliance rate | 100% | 100% | Not available | Dated inspection record required |
| **Quality** | Defect rate | < 1.0% | 0.2% | Not available | QA/QC inspection data required |
| **Quality** | Rework rate | < 2.0% | 0.6% | Not available | Cost-code and QA/QC source required |

### 6.2 System and delivery KPIs — verified actuals

These are the only KPIs in this report with a current, dated actual. They measure the platform and its delivery process, not the construction portfolio. The targets shown are the management standards applied in this report; they are not historical contractual commitments.

| Category | KPI | Target | Actual on Dec 21 | Status |
| :--- | :--- | :--- | :--- | :--- |
| **System** | Test pass rate, `main` | 100% | 100% (31 of 31) | MET |
| **System** | Test pass rate, PR #6 branch | 100% | 100% (50 passed, 15 subtests passed) | MET |
| **System** | API liveness | HTTP 200 | HTTP 200 | MET |
| **System** | Readiness (database) | `true` | `true` | MET |
| **System** | CI success, last 15 runs | 100% | 100% | MET |
| **System** | CI cadence | At least one code-verification run per week | 1 (run 50500208484, PR #6, Dec 19); none on `main` | MET (pull-request triggered only) |
| **System** | Scheduled verification run | Weekly `schedule` trigger | No `schedule` trigger in workflow | NOT MET |
| **Delivery** | Open pull-request age, maximum | 14 days | 226 days (PR #2) | NOT MET |
| **Delivery** | Newest open pull request age | 14 days | 2 days (PR #6) | MET |
| **Reporting** | Portfolio-source freshness | 7 days or less | 182 days | NOT MET |
| **Reporting** | Permit-source freshness | 7 days or less | 274 days | NOT MET |
| **Reporting** | Weekly report cadence | One per week | 3 consecutive on-time reports; 3 of 21 weeks (14.3%) | PARTIAL |
| **Data quality** | Permit records with square footage populated | 100% | 9.7% | NOT MET |
| **Control** | Acceptance criteria follow-through | 100% | 1 of 8 criteria | NOT MET |
| **Control** | Recommendations tracked in issues | 100% | 0 of 12 recommendations | NOT MET |
| **Staged-work governance** | Staged metrics labeled and unclaimed | 100% | 5 of 5 STAGED, 0 LIVE claims, human approval gate documented [18] | MET |

The final row is new. It records that the new scorecard work is labeled correctly. It is a governance-quality measure for the repository, not an operations measure.

### 6.3 Control follow-through scorecard

| Control | Target | Actual on Dec 21 | Status |
| :--- | :--- | :--- | :--- |
| December 14 acceptance criteria met | 8 of 8 | 1 of 8 | NOT MET |
| Recommendations converted to tracked issues | 12 of 12 | 0 of 12 | NOT MET |
| Source pack delivered by December 18 | 1 of 1 | 0 of 1 | NOT MET |
| Owner escalation of the source-pack miss recorded | 1 of 1 | 0 of 1 | NOT MET |
| Permit disposition recorded for P-1034 by December 17 | 1 of 1 | 0 of 1 | NOT MET |
| Project Alpha closeout evidence refreshed by December 18 | 1 of 1 | 0 of 1 | NOT MET |
| Project Golf and Echo continuity reconciled by December 18 | 1 of 1 | 0 of 1 | NOT MET |
| Permit-data decision recorded by December 18 | 1 of 1 | 0 of 1 | NOT MET |
| Read-only financial access restored by December 18 | 1 of 1 | 0 of 1 (invalid credential confirmed) | NOT MET |
| Pull-request merge-or-close decisions by December 18 | 3 of 3 | 0 of 3 | NOT MET |
| CI run and endpoint snapshots recorded | 1 of 1 | 1 of 1 | MET |
| Weekly report published | 1 of 1 | 1 of 1 | MET |

### 6.4 KPI commentary

The business KPI layer is **not reportable** for this week: ten of ten business metrics lack a current source. The system layer is strong on correctness (tests, liveness, readiness, CI success) and, for the first time since November 14, on code-verification cadence, although only through a pull request and not on `main`. The control layer is the weakest: two of twelve control KPIs met, both procedural. The pattern is unchanged in substance: the platform works when exercised, but the operating rhythm produces a report without producing the data the report requires, and it has not yet produced a single tracked corrective action.

---

## 7. Challenges and Recommendations

### 7.1 Status of December 14 recommendations

| # | December 14 recommendation | Due | Status on Dec 21 | Evidence |
| ---: | :--- | :--- | :--- | :--- |
| 1 | Escalate the missed source pack to the owner; open one GitHub issue per action | Dec 15 | **NOT MET** | No issue, commit, or dated escalation record |
| 2 | Obtain and record the jurisdiction's disposition for permit P-1034 | Dec 17 | **NOT MET** | 186 days since submission; deadline passed |
| 3 | Publish the controlled weekly source pack (Appendix B), signed by project managers and the controls lead | Dec 18 | **NOT MET** | 0 source packs; 0 commits to `main` December 15–21 |
| 4 | Verify Project Alpha closeout evidence (CO, punch list, lien waivers, warranties, as-builts, O&M, final account, client acceptance) | Dec 18 | **NOT MET** | 182 days since last record; no evidence |
| 5 | Reconcile Project Golf and Project Echo continuity and the five earlier permits | Dec 18 | **NOT MET** | No disposition recorded |
| 6 | Decide whether to isolate the simulated permit data or connect an authoritative feed | Dec 18 | **NOT MET** | No commit isolating the dataset; no decision record |
| 7 | Restore read-only financial reporting access and export the `revenue.dashboard` view weekly | Dec 18 | **NOT MET** | Stripe HTTP 401; credential prefix is not Stripe-format; revenue project unreachable |
| 8 | Complete the revenue-ledger go-live checklist with explicit human approval | Before first live invoice | **NOT STARTED** | Test mode; `TEST-0001` still listed for cleanup |
| 9 | Record a merge-or-close decision for each open pull request | Dec 18 | **NOT MET** | 0 decisions on PRs #2–#4; PR #6 opened December 19 |
| 10 | Add a scheduled weekly verification run and retain endpoint output with the report | Dec 21 | **PARTIAL** | Endpoint snapshots attached to this report and the report-commit CI runs; workflow still has no `schedule` trigger |
| 11 | Open one GitHub issue per recommendation with owner, due date, and acceptance evidence | Dec 15 | **NOT MET** | 0 open and 0 closed issues |
| 12 | Name a primary publisher and backup; enforce the Friday 12:00 ET cut-off | Dec 21 | **PARTIAL** | Third consecutive on-time report, published Monday ~09:15–09:25 ET; no named publisher or backup on record |

Ten recommendations are past due or unmet (items 1–7, 9, and 11), one is unstarted (item 8), and two are partial (items 10 and 12). None is fully met. Two consecutive reports have now recorded the same unmet recommendations, which is the definition of an open control loop.

### 7.2 New and carried-forward challenges

| Priority | Challenge | Operational implication | Recommendation | Accountable role | Target timing |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Critical | December 14 acceptance criteria unmet for two consecutive cycles; 0 tracked issues | Management reporting continues without current project, cost, cash, safety, quality, or RFI data, and no corrective action has an owner of record | Hold an owner-level review before December 28; for each open item, record one of three decisions — deliver by a new date, delegate to a named owner, or formally close with rationale; open one GitHub issue per decision | Michael F. O'Rourke (Owner) / Operations Manager | December 22 |
| Critical | Permit P-1034 has no recorded disposition for 186 days; December 17 deadline passed | Project Echo's framing sequence may be constrained by an unresolved permit; holiday closure of municipal offices reduces the response window | Contact the jurisdiction in writing, record the escalation, and obtain the written disposition; schedule any inspection before December 31 | Project Echo Manager / Permit Coordinator | December 24 |
| Critical | No current project, financial, safety, quality, or RFI data (182 days, six months) | Delivery, cash, margin, safety, and quality cannot be assessed, including year-end close positions | Publish the controlled weekly source pack in Appendix B, signed by each project manager and the project-controls lead | Project Controls Lead | December 23 |
| Critical | Financial reporting credential is not a Stripe-formatted key | All cash, billing, and payment reporting is blocked; the prior "renew the key" guidance was likely misdirected | Provision a valid read-only restricted key, confirm the revenue project reference, and export the `revenue.dashboard` view | Finance Systems Lead | December 23 |
| High | Project Alpha closeout unverified for 182 days | Retention, final billing, warranty, and client acceptance remain open; year-end revenue recognition may depend on it | Verify certificate of occupancy, final inspection, punch list, lien waivers, warranties, as-builts, O&M manuals, final account, and client acceptance | Project Alpha Manager | December 23 |
| High | Project Golf and Project Echo continuity is unrecorded | Portfolio counts and trend comparisons are inconsistent across periods | Confirm whether Golf was closed, merged, renamed, or removed; record Echo's initiation; reconcile the five earlier permits | Operations Manager | December 23 |
| High | Permit monitor data is synthetic and 274 days old; isolation decision overdue | The dataset cannot substantiate compliance, coverage, or market opportunity | Move the simulation out of the reporting path in a recorded commit; connect an authority-confirmed feed with timestamped source evidence | PermitStream Product Owner | December 23 |
| Medium | Four open PRs, three undecided for 153–226 days; PR #6 adds a fourth | Undecided changes accumulate faster than they are resolved; the governance gate remains untrustworthy | Record a merge-or-close decision for PRs #2, #3, and #4; for PR #6, name a reviewer and resolve or defer the three reconciliation gates before marking it ready | Engineering Lead | December 28 |
| Medium | PR #6 reconciliation depends on original `scorecard.py` and register unavailable in this environment | The scorecard is contract-derived and cannot be certified against the original until reconciled | Retrieve the original files from the owner's environment, reconcile `CTX` field names, KV-cache dtype defaults, and error codes, then update the PR evidence label | Stephanie.ai Platform Lead | December 28 |
| Medium | No scheduled verification run; gate metrics are empty | Production performance cannot be trended or alerted | Add a weekly `schedule` trigger to the workflow and retain `/health`, `/ready`, and `/metrics/gates` output with the report | Platform Operations Lead | December 28 |
| Medium | Reporting cadence is only three cycles old after a 133-day gap; publisher unnamed | A single missed cycle, especially in the holiday week, would return the record to its prior state | Name a primary publisher and a backup for December 28; publish by Friday, December 25, or schedule a confirmed exception date | Operations Manager | December 24 |
| Low | Prior reports undercounted baseline ages by seven days | Internal arithmetic errors weaken trust in the report's own numbers | Retain the corrected arithmetic check (Section 2.5) as a standing step before publication | Report Publisher | December 28 |

The recommended sequence is to secure the owner-level decision on the control loop first, because every other row depends on someone owning it; restore authoritative data and financial access second; validate the outstanding permit and closeout exposures third; and resolve delivery-pipeline hygiene and PR #6 reconciliation last. Reversing that order would produce faster-looking reports built on weaker evidence.

### 7.3 Next-cycle acceptance criteria

1. Every open item from Sections 7.1 and 7.2 carries one recorded owner-level decision: deliver by a new date, delegate, or formally close with rationale.
2. The six business domains — project status, job cost, cash, safety, quality, and RFI/change — have dated sources no older than seven days, or a signed deferral with a new date.
3. Permit P-1034 has a recorded authority disposition or a written escalation to the jurisdiction, with a named owner.
4. Project Alpha closeout evidence is complete, or the missing items are documented with dates and owners.
5. The permit-data isolation or authoritative-feed decision is recorded in a repository commit.
6. Each open pull request (#2, #3, #4, #6) has a merge-or-close decision with a date and rationale.
7. A CI run for the weekly report commit is recorded, and the three runtime endpoint snapshots are attached to the report.
8. A read-only revenue-ledger export is available with a valid credential, or the access blocker is documented with a fix date and an accountable owner.

Criterion 7 is retained because it is the only one that has been met. Criterion 1 is new and is the one that makes the others likely to succeed.

### 7.4 Rating sensitivity

- A recorded owner decision on the open items would move control follow-through from **red** toward **amber** even before the underlying work is complete, because it establishes accountability.
- A complete source pack by December 23 would let the December 28 report move financial, schedule, safety, and quality KPIs from **not available** to actual, target, variance, and trend.
- A recorded P-1034 disposition or escalation and a refreshed six-permit register would move permit compliance from **unrated** to amber or green, depending on the authority response.
- A valid read-only Stripe key and a `revenue.dashboard` export would move cash, billing, and receivables from **unavailable** to reportable.
- Dated Alpha closeout evidence would move closeout from **unverified** to verified; missing documents would keep it unverified with a specific remediation list.
- Merging or closing the three older PRs and setting a date for PR #6 would move the delivery pipeline from **amber** to **green**.
- Weekly production `/health`, `/ready`, and `/metrics/gates` exports would move platform health from local-green to production-green after two baseline cycles.

---

## 8. Project Closeout

The latest portfolio record placed Project Alpha in closeout at 99% complete and stated that final inspections had passed, a certificate of occupancy had been issued, and the digital handover package was being compiled. That record is dated June 22 and has not been independently refreshed. Project Charlie's closeout was described as validated in the March 23 report, but no current evidence is available. [2] [13]

| Project / closeout item | Last recorded condition | Age | Status on Dec 21 | Required confirmation |
| :--- | :--- | ---: | :--- | :--- |
| Project Alpha | 99% complete; final inspections and certificate of occupancy reportedly complete; handover package in progress | 182 days | Not verified | Final client acceptance, punch-list closure, final account, warranties, as-builts, O&M manuals, lien waivers, archive location |
| Project Charlie | Closeout documentation reportedly validated; client satisfaction 4.9 of 5.0 | 273 days | Not verified | Warranty register, client-satisfaction record, and archival retention |
| All active projects | No current closeout checklist or turnover register located | N/A | Not rated | Project-level checklist with document owner, due date, status, and acceptance evidence |

| Closeout deliverable | Project Alpha | Project Charlie | Evidence required |
| :--- | :--- | :--- | :--- |
| Certificate of occupancy | Reported issued; unverified | Not applicable | Dated certificate on file |
| Final inspection record | Reported passed; unverified | Not verified | Signed inspection card or authority record |
| Punch list | Reported in progress | Not verified | Closed punch list with client sign-off |
| Lien waivers | Not evidenced | Not evidenced | Conditional and unconditional waivers through final payment |
| Warranties | Not evidenced | Not evidenced | Manufacturer and workmanship warranty register |
| As-built drawings | Not evidenced | Not evidenced | Current as-built set with revision date |
| O&M manuals | Not evidenced | Not evidenced | Delivered manual with receipt acknowledgment |
| Final account reconciliation | Not evidenced | Not evidenced | Contract, changes, retainage, and final payment reconciled |
| Client acceptance | Not evidenced | Not evidenced | Signed acceptance or substantial-completion record |
| Archive and retention | Not evidenced | Not evidenced | Indexed handover package location and retention date |
| Retention release | Not evidenced | Not evidenced | Release per contract and lien-waiver status |
| Closeout notice | Not evidenced | Not evidenced | Formal notice to client and authority |

Project Alpha's 99% record is now six months old. If the June 22 statement was accurate, Alpha should have been complete for months, which would make retention release, final billing, and warranty start dates overdue; if it was not, the schedule has been unmanaged for half a year. The record does not allow the organization to distinguish between those two very different outcomes.

One forward-looking note: the run-provenance schema in PR #6 — canonical SHA-256 receipt digests, hash-only on-chain commitments, and project data kept off-chain — is directly applicable to closeout and permit evidence. A certificate of occupancy, a lien waiver, or an authority disposition could each be recorded as a dated document with a digest, so that later claims can be checked against a tamper-evident record. That is a design option for a future cycle; no closeout or permit record uses this pattern today. [20]

> **Closeout control requirement:** No project should be marked complete solely on percent complete or an anticipated milestone. Completion should require dated evidence of inspections, authority approvals, commercial reconciliation, contractual deliverables, client acceptance, and controlled document archiving.

---

## Appendix A — Verification evidence log

| # | Check | Method | Result | Timestamp (UTC) |
| ---: | :--- | :--- | :--- | :--- |
| 1 | Test suite, `main` | `.venv/bin/python -m pytest -q` (Python 3.12.3) | 31 passed, 0 failed, 1 warning, 0.90 s | 2026-12-21 14:05 |
| 2 | Test suite, PR #6 branch | `pytest -q` in a worktree of `feat/stephanie-scorecard-v01-expanded-coverage` | 50 passed, 1 warning, 15 subtests passed, 0.98 s | 2026-12-21 14:05 |
| 3 | Scorecard tests only | `pytest -q tests/test_scorecard.py` and `python -m unittest -q tests/test_scorecard.py` | 19 passed, 15 subtests passed; unittest 19 tests OK | 2026-12-21 14:05 |
| 4 | Application start | `.venv/bin/uvicorn app.api.app:app --host 127.0.0.1 --port 8011` | Startup complete; listening | 2026-12-21 14:05 |
| 5 | Liveness | `GET /health` | HTTP 200; status ok; version 0.1.0; checkpointer reports non-Postgres database URL | 2026-12-21 14:05 |
| 6 | Readiness | `GET /ready` | HTTP 200; ready true; database true; Redis null (not configured) | 2026-12-21 14:05 |
| 7 | Gate metrics | `GET /metrics/gates` | HTTP 200; `{"metrics":{}}`; zero samples in the local database | 2026-12-21 14:05 |
| 8 | Repository history | `git log --all`; `git branch -r` | 23 commits on `main`, 28 across all refs; `main` last commit `1f30ed9` on 2026-12-14; one commit `b1bdc3b` on 2026-12-19 on a feature branch; zero commits to `main` December 15–21 | 2026-12-21 14:04 |
| 9 | CI history | `gh run list --limit 15` | 15 of 15 runs successful; latest 50500208484 (PR #6) on 2026-12-19; none on `main` December 15–21; workflow has no `schedule` trigger | 2026-12-21 14:04, 14:08 |
| 10 | Pull requests | `gh pr view` for #2, #3, #4, #5, #6 | #6 draft, `MERGEABLE`/`CLEAN`, build `SUCCESS`; #2, #3, #4 `MERGEABLE`/`CLEAN`, no review decision; #5 merged | 2026-12-21 14:04–14:05 |
| 11 | Issues | `gh issue list --state all` | Zero open and zero closed issues | 2026-12-21 14:04 |
| 12 | PR #6 content review | Register, verifier, and PR body | 5 STAGED metrics, 0 LIVE claims; human approval authority recorded; 3 reconciliation gates listed | 2026-12-21 14:05 |
| 13 | Permit dataset | JSON parse and aggregation | 145 records; \$158,209,185; 30 municipalities; 14 records with square footage; all records "Issued" on 2026-03-22 | 2026-12-21 14:06 |
| 14 | Stripe reporting access | Read-only `GET /v1/balance` and `/v1/invoices`; credential prefix inspection | HTTP 401; "Invalid API Key provided: fb659ead…"; prefix not Stripe-format | 2026-12-21 14:05 |
| 15 | Supabase project access | Session connector `list_projects` | Only `nobleport-command` visible, status `INACTIVE`; revenue project not reachable | 2026-12-21 14:05 |
| 16 | Reporting cadence and ages | Date arithmetic against report inventory | 12 reports in 2026; 8 of 11 intervals at 7 days; 3 consecutive on-time; baseline ages corrected (Section 2.5) | 2026-12-21 14:06 |
| 17 | CI run for this report | GitHub Actions on push of the initial report commit | Run 50818978829 completed successfully in 24 s (commit `d460e5f`) | 2026-12-21 14:11 |

## Appendix B — Required weekly source pack

| Data domain | Minimum fields | Accountable owner | Due |
| :--- | :--- | :--- | :--- |
| Project status | Project ID, baseline finish, forecast finish, percent complete, schedule variance, next milestone, top constraint | Each project manager | Wednesday 12:00 ET (holiday-adjusted) |
| Job cost | Committed cost, actual cost, estimate to complete, estimate at completion, contingency, approved and pending change orders | Project Controls Lead | Wednesday 12:00 ET (holiday-adjusted) |
| Cash and billing | Bank balance, AR aging, AP aging, retainage, 13-week cash forecast, milestone billing status | Finance Lead | Wednesday 12:00 ET (holiday-adjusted) |
| Safety | Man-hours, recordable incidents, lost-time cases, inspections completed, open corrective actions | Safety Officer | Wednesday 12:00 ET (holiday-adjusted) |
| Quality | Inspections completed, defects, rework cost, open punch items, closure evidence | Quality Lead | Wednesday 12:00 ET (holiday-adjusted) |
| RFI and change | Open and closed counts, aging, cost impact, schedule impact, responsible party | Project Engineer | Wednesday 12:00 ET (holiday-adjusted) |
| Permits | Jurisdiction, permit number, type, status, submission date, approval date, expiration, inspection, conditions | Permit Coordinator | Wednesday 12:00 ET (holiday-adjusted) |
| Closeout | Checklist status, certificate of occupancy, punch list, lien waivers, warranties, as-builts, O&M, final account, client acceptance | Project Manager | Wednesday 12:00 ET (holiday-adjusted) |
| System | `/health`, `/ready`, `/metrics/gates`, test pass rate, CI status | Platform Operations Lead | Wednesday 12:00 ET (holiday-adjusted) |

The due day is moved from Friday to Wednesday 12:00 ET for this cycle only, so that the pack for the December 28 report is assembled before the December 24–26 holiday closure. The Operations Manager should confirm the adjusted date when naming the publisher (Section 7.1, item 12).

## Appendix C — Schedule governance and remediation-gate addendum

> Evidence class **VERIFIED** (read-only checks run December 21, 2026, 14:00–14:10 UTC) and **REPORTED** (scorecard output reproduced from the committed verifier).

### C.1 Weekly schedule configuration

| Field | Observed value | Change from December 14 | Assessment |
| :--- | :--- | :--- | :--- |
| Schedule ID | `oFWRoDJNfv4grSJ8URujB1` | Unchanged | — |
| Cron | `0 0 9 * * 1 America/New_York` (Mondays, 09:00 ET) | Unchanged | Meets the 7-day cadence |
| Run mode | `full_auto` | Changed from `ask_user` | **Owner decision required** |
| Connector accounts | `{}` (none) | Unchanged | Schedule has no connector scope |
| Prompt scope | Generates this report only | Unchanged | Does not run `verify_gates.py`, open issues, or update the roadmap |

The move from `ask_user` to `full_auto` matches the unattended delivery this report required. It also means the schedule will run without confirmation for any future prompt change, so the owner should confirm that this is intended. Because the prompt is report-only, the schedule keeps the cadence green while control follow-through stays red: the verifier's 0-of-7 result has to be reproduced by hand each week.

### C.2 Remediation-gate scorecard (roadmap dated December 14)

The December 14 roadmap set seven gates (G1 control owner; G2 action-issue tracking; G3 active branch rule; G4 second reviewer or a documented exception; G5 data ownership; G6 revenue-reporter migration; G7 export manifest). Its verifier is now committed at `reports/analysis/assets/verify_gates.py`, with its output in `reports/analysis/gate_scorecard_2026-12-21.json` and the roadmap at `reports/analysis/remediation_roadmap_2026-12-14.md`.

| Result | Value |
| :--- | :--- |
| Gates passed | **0 of 7** |
| Verifier exceptions | 0 (every check ran) |
| Exit code | 1 (red) |
| G1–G2 | No `reports/actions/CONTROL_OWNER.md`; 0 action issues |
| G3–G4 | No active branch protection, ruleset, or required approval; 1 collaborator and no documented exception |
| G5 | No data-ownership record |
| G6–G7 | No `revenue_reporter` migration; no export manifest |

These results were unchanged from December 14. The scorecard is reproducible: `python3 reports/analysis/assets/verify_gates.py` (read-only; requires `gh` to be authenticated).

## References

1. [Weekly Progress Report — December 14, 2026 (prior report)](weekly_progress_report_2026-12-14.md)
2. [Weekly Progress Report — June 22, 2026 (origin of portfolio baseline)](weekly_progress_report_2026-06-22.md)
3. [Weekly Progress Report — July 20, 2026 (portfolio baseline repeated)](weekly_progress_report_2026-07-20.md)
4. [Weekly Progress Report — July 27, 2026](weekly_progress_report_2026-07-27.md)
5. [Permit monitoring dataset — March 22, 2026](../permits/permits_2026-03-22.json)
6. [Processed permit-priority summary — March 22, 2026](../permits/processed_2026-03-22.json)
7. [Permit monitor generator — deterministic simulated permit data](../../scripts/fetch_permits.py)
8. [NoblePort construction revenue pipeline — design and operating rules](../../supabase/revenue/REVENUE_PIPELINE.md)
9. [Revenue ledger schema, controls, and audit chain](../../supabase/revenue/migrations/20261113000000_revenue_ledger.sql)
10. [NoblePort repository README — audit-first supervisor architecture](../../README.md)
11. [CI workflow — flake8 and pytest](../../.github/workflows/python-app.yml)
12. [PR #4 — canonical governance checker](https://github.com/gcagentgit/nobleport/pull/4)
13. [Weekly Progress Report — March 23, 2026 (Project Charlie closeout baseline)](weekly_progress_report_2026-03-23.md)
14. [PR #2 — Stephanie.ai Live Voice Launch Gate v1](https://github.com/gcagentgit/nobleport/pull/2)
15. [PR #3 — Hermes channel drivers behind a governed gateway](https://github.com/gcagentgit/nobleport/pull/3)
16. [PR #5 — construction revenue ledger](https://github.com/gcagentgit/nobleport/pull/5)
17. [PR #6 — staged Stephanie.ai scorecard v0.1, ExpandedCoverage tests, and run provenance schema](https://github.com/gcagentgit/nobleport/pull/6)
18. [Stephanie.ai model and operations scorecard register — PR #6 branch](https://github.com/gcagentgit/nobleport/blob/feat/stephanie-scorecard-v01-expanded-coverage/eval/scorecard_register.json)
19. [Run-provenance verifier — PR #6 branch](https://github.com/gcagentgit/nobleport/blob/feat/stephanie-scorecard-v01-expanded-coverage/eval/provenance.py)
20. [Stephanie.ai run-provenance JSON Schema — PR #6 branch](https://github.com/gcagentgit/nobleport/blob/feat/stephanie-scorecard-v01-expanded-coverage/schemas/stephanie_run_provenance.schema.json)

---

<sub>Report control: generated by the Haven't.ai Construction Operations Manager Sub-Agent from dated repository, CI, API, and connector evidence on December 21, 2026. No figure is a production actual unless labeled VERIFIED. Human review and approval are required before any distribution outside NoblePort Systems.</sub>
