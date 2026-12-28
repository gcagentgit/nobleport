<h1 style="font-family: DejaVu Sans;">Weekly Progress Report: Haven’t.ai Construction Operations Manager Sub-Agent</h1>

| Report field | Value |
| :--- | :--- |
| Report date | December 28, 2026 |
| Reporting period | December 22–28, 2026 |
| Report ID | WPR-2026-12-28 |
| Prepared by | Haven't.ai Construction Operations Manager Sub-Agent |
| Prepared at | December 28, 2026, 14:09 UTC (consolidated 14:09 UTC) |
| Distribution | NoblePort Executive Team, Project Managers, Field Supervisors |
| Report classification | Operational-control report with delivery-activity update and year-end control escalation |
| Human review | Not reviewed or approved by a human as of this report |
| Repository record | `reports/weekly/weekly_progress_report_2026-12-28.md` |
| Prior report | WPR-2026-12-21, 7 days prior |

> **Report status: limited assurance.** This report separates three evidence classes: **VERIFIED** (a dated check executed for this report), **REPORTED** (a figure taken from a separate workspace's run log and not re-executed here), and **HISTORICAL** (a dated repository baseline that has not been refreshed); **UNAVAILABLE** marks a metric for which no dated source exists. No historical value is presented as a current-week actual. The weekly cadence held for a fourth consecutive cycle on the last reporting day of 2026, but no new code, decision, or business record reached `main` during the reporting period, and none of the eight acceptance criteria set on December 21 was met beyond the procedural CI-and-endpoint item.

### Report at a glance

| Dimension | Status on December 28, 2026 |
| :--- | :--- |
| Platform verification | 31 of 31 tests passed on `main`; 52 of 52 passed on the PR #7 branch (including its 21 new verifier tests); 3 of 3 runtime endpoints returned HTTP 200 |
| Delivery activity | 0 commits on `main`, 0 commits on any branch during Dec 22–28; 5 open pull requests (#2, #3, #4, #6, #7); 0 review decisions |
| Portfolio data | 189 days old; project and financial performance not rated for this week |
| Permit data | Synthetic monitor dataset 281 days old; project permit register 189 days old; P-1034 has had no disposition for 193 days |
| Essex live permit lane | REPORTED 98 new permits and 9 HIGH alerts for Dec 17–20; 11 of 34 municipalities live; no run recorded after Dec 20; three owner decisions open since Dec 17 |
| Remediation-gate scorecard | 0 of 7 gates passed (re-run Dec 28, 0 exceptions, exit 1); branch ruleset exists but is disabled |
| Control follow-through | 1 of 8 acceptance criteria from December 21 met (procedural); 0 GitHub issues; two consecutive cycles with no tracked corrective action |
| Reporting cadence | Fourth consecutive on-time report (7-day interval); 9 of 12 intervals at the 7-day standard |
| Next report | January 4, 2027 |

## Data provenance and freshness

| Data class | Latest available source | As-of date | Age on Dec 28 | Evidence class | Use in this report |
| :--- | :--- | :--- | ---: | :--- | :--- |
| Supervisor runtime contract | Local boot of `app.api.app:app` v0.1.0; three endpoint checks | Dec 28, 2026 | 0 days | VERIFIED | System performance section only; not production telemetry |
| Test suite | `pytest -q` on `main` and on the PR #7 branch | Dec 28, 2026 | 0 days | VERIFIED | Code-integrity KPI |
| Remediation-gate scorecard | `verify_gates.py --json` (read-only, committed in PR #7) | Dec 28, 2026 | 0 days | VERIFIED | Control follow-through and KPI sections |
| Repository state | `git log --all`; 25 commits on `main`; last commit `197db65` (Dec 21) | Dec 21, 2026 | 7 days | VERIFIED | Delivery activity |
| CI pipeline | GitHub Actions, 15 most recent runs; last two Dec 24 | Dec 24, 2026 | 4 days | VERIFIED | CI success and cadence KPI |
| Pull-request state | `gh pr view` for PRs #2–#7; rulesets and collaborators API | Dec 28, 2026 | 0 days | VERIFIED | Delivery-pipeline assessment |
| WPR-2026-12-21 addenda | PR #7 branch `reports/wpr-2026-12-21`: Essex live permit lane, schedule governance, gate scorecard | Dec 24, 2026 | 4 days | VERIFIED (branch code) / REPORTED (Essex figures) | Permit section; not merged to `main` |
| Essex County live permit lane | Run logs in the separate Essex permit-monitor workspace (tasks `66Ai8AQqXLBfmcmrk4GmLo` and `UnLF6xTUrsWLLxwxBhh7A2`), as recorded in the PR #7 addendum | Dec 20, 2026 | 8 days | REPORTED | Permit section only; not re-executed here |
| Revenue-ledger design | PR #5 merge and SQL migration | Nov 14, 2026 | 44 days | VERIFIED | Control design only; no ledger values |
| Revenue-ledger values | Supabase revenue project; Stripe read-only API | Not reachable | N/A | UNAVAILABLE | Financial metrics not rated |
| Portfolio project and finance baseline | Weekly report dated June 22, carried in July 20 report | June 22, 2026 | 189 days | HISTORICAL | Baseline only; refresh required |
| Project permit register | Weekly report dated June 22 | June 22, 2026 | 189 days | HISTORICAL | Baseline only; not authority-confirmed |
| Permit monitor dataset | `reports/permits/permits_2026-03-22.json` | Mar 22, 2026 | 281 days | HISTORICAL / SIMULATED | Demonstration analytics only |
| Safety, quality, and RFI records | No dated source located | Not available | N/A | UNAVAILABLE | Not rated |
| Source pack and acceptance evidence | No dated source located | Not available | N/A | UNAVAILABLE | Control follow-through not evidenced |

Five data classes are current (0–7 days), one more than last week, because the gate verifier can now be re-run against live repository state and produces dated output. Those classes still describe the platform and its delivery process, not the projects. The business-critical classes are 189–281 days old, and three classes remain unavailable. The Essex lane is the first operational permit source in this program with a dated run log; it is one week old, external to this repository, and not yet connected to the weekly report on `main`. Only the platform layer can be rated from current evidence; every construction-operations conclusion in this report is therefore either historical or explicitly unrated. Figure 1 shows the source-age split, the acceptance-criteria and remediation-gate scorecards, and the reporting cadence.

![Figure 1. Reporting health on December 28, 2026. Panel A shows the age of each reporting source against a 7-day freshness standard; panel B scores the eight acceptance criteria set on December 21 and the seven December 14 remediation gates; panel C shows the 2026 weekly report cadence and its gaps.](assets/reporting_health_2026-12-28.png)

*Figure 1. Panel A: age of each reporting source on December 28, 2026, against a 7-day freshness standard. Panel B: status of the eight acceptance criteria set in WPR-2026-12-21 and of the seven remediation gates in the December 14 roadmap. Panel C: weekly report cadence in 2026, with the 7-day standard applied to each interval. Sources: git history, GitHub Actions, GitHub pull-request and ruleset state, local test runs, runtime endpoints, `verify_gates.py`, and repository datasets. The figure is reproducible with `python reports/weekly/assets/make_reporting_health_2026-12-28.py`.*

---

## 1. Executive Summary

The week ending December 28, 2026 is the fourth consecutive on-time reporting cycle since the cadence was restored on December 7, and it is the first full week of the holiday period. The platform remained stable: 31 of 31 tests pass on `main`, the PR #7 branch adds 21 verifier tests that all pass (52 of 52), and all three runtime endpoints returned HTTP 200. The Essex County live permit lane, introduced last week in an unmerged addendum, is the most substantial operational development of the month: it ran for four days (December 17–20) and delivered 98 new permits and 9 HIGH-priority owner alerts to the owner.

The construction-operations layer on `main` did not move. There were no commits to `main` or to any branch during December 22–28, no project update, no job-cost or cash export, no safety or quality record, no permit disposition for the project register, and no source pack. Every operational measure in this report is exactly seven days older than it was in WPR-2026-12-21. The Essex lane's last recorded run was December 20; no run is recorded for December 21–27, which is either a holiday suspension or a gap, and the record does not say which.

The central finding is unchanged: the control loop is open, and the December 21 commitments are now a week past due. WPR-2026-12-21 set eight acceptance criteria with December 23–28 targets. As of this report, only criterion 7 — the CI run and endpoint snapshots for this report — is met, and it is procedural. The independent remediation-gate verifier committed in PR #7 still scores 0 of 7: no control owner on record, zero action issues, merge protection that exists only as a disabled ruleset, a single collaborator, no data-ownership record, and no revenue reporter or export manifest. Two consecutive reports have recorded zero tracked corrective actions, which means the report is the only place where the work of this program is described.

The delivery pipeline accumulated one more open item. PR #7 (report addenda and gate verifier) has been open, green, and unreviewed for seven days; with PRs #2, #3, #4, and #6, the repository now holds five undecided pull requests. None has a review decision.

The platform is still not the constraint. The constraint is operating discipline: source-pack delivery, permit follow-up, closeout evidence, credential repair, merge-or-close decisions, and a named owner of record for each open item. A green platform does not imply healthy projects, healthy cash flow, or compliant permits; it means the tooling that should record those outcomes is functioning.

| Achievement | Evidence | Significance |
| :--- | :--- | :--- |
| Reporting cadence sustained through the year-end week | Reports dated Dec 7, 14, 21, and 28, each 7 days apart | Fourth consecutive on-time cycle; 9 of 12 intervals at the 7-day standard in 2026 |
| Live Essex permit lane delivering owner alerts | REPORTED: 98 new permits and 9 HIGH alerts, Dec 17–20; 35 passing tests in its own workspace; finalize step refuses to send `PENDING_SEND` | First operational permit signal in this program that is neither historical nor simulated; remains external to this repository [17] [18] |
| Reproducible remediation scorecard | `verify_gates.py` re-run Dec 28: 0 of 7, 0 exceptions, exit 1; output retained at `reports/weekly/assets/gate_scorecard_2026-12-28.json` | The gate state is now measured each week rather than assumed [17] |
| Platform stability confirmed | 31 passed, 0 failed, 0.93 s on `main`; 52 passed, 0 failed, 1.10 s on PR #7 branch; `/health`, `/ready`, and `/metrics/gates` each HTTP 200 | No regression from December 21 |
| Acceptance criteria made auditable | All eight December 21 criteria reviewed against dated evidence | Converts prior commitments into a scorecard rather than an assumption (Figure 1, panel B) |

### Overall system performance

| Domain | Evidence on Dec 28 | Rating |
| :--- | :--- | :--- |
| Code integrity | 31 of 31 tests pass on `main`; 52 of 52 on PR #7 branch; CI last 15 runs all successful | **GREEN** |
| Runtime contract | 3 of 3 endpoints HTTP 200; database reachable; Redis disabled locally | **GREEN** (local verification only) |
| Delivery pipeline | 0 commits in 7 days; 5 open PRs (9–233 days); 0 review decisions; last two CI runs both `pull_request`-triggered | **AMBER** |
| Production operations | No production health, readiness, or telemetry export | **UNRATED** |
| Project delivery | Five-project baseline dated June 22 (189 days) | **UNRATED** |
| Financial performance | June 22 baseline only; Stripe key still invalid; revenue-ledger values inaccessible | **UNRATED** |
| Permit compliance | June 22 register; March 22 simulated dataset; P-1034 unresolved 193 days; Essex live lane REPORTED, 11 of 34 towns | **UNRATED** (project permits); **AMBER** (Essex lane) |
| Reporting cadence | 4 consecutive on-time reports; 9 of 12 intervals at 7 days | **GREEN** for the current cycle; **AMBER** for the 22-week record |
| Control follow-through | 1 of 8 acceptance criteria met (procedural); 0 of 7 remediation gates; 0 tracked issues | **RED** |

The overall rating is **green at the platform layer, amber at the delivery layer, unrated at the operations layer, and red at the control-follow-through layer**. The Essex lane is the one operational bright spot, and it is rated amber because its own three owner decisions have been open since December 17 and its run log has no entry after December 20.

### Week in review

| Activity | Count | Note |
| :--- | ---: | :--- |
| Commits to `main` | 0 | Last commit December 21 (`197db65`, report only) |
| Commits to feature branches | 0 | PR #7 branch last updated December 24 (`288809d`, before the period) |
| Pull requests opened | 0 | Five open at period end |
| Pull requests merged or closed | 0 | Last merge November 14 (PR #5) |
| CI workflow runs | 2 | Both on December 24 (`pull_request` events: PR #7 run 51625900488, PR #3 run 51625894526), both successful |
| Tests executed (local) | 31 on `main`; 52 on PR #7 branch | 31 passed and 52 passed, 0 failed |
| Runtime endpoint checks | 3 | 3 of 3 returned HTTP 200 |
| Remediation-gate checks | 7 | 0 passed, 0 exceptions |
| Weekly reports published | 1 | This report; fourth consecutive on-time cycle |
| Permit datasets refreshed | 0 | Latest dataset March 22; Essex lane run log last entry December 20 |
| New project, finance, safety, or quality records | 0 | No dated source located |
| Source packs received | 0 | December 23 due date passed |
| GitHub issues opened or closed | 0 | All December 21 recommendations remain untracked |
| Acceptance criteria met | 1 of 8 (criterion 7, procedural) | See Section 6.3 |

---

## 2. Project Planning and Execution

### 2.1 Portfolio status — historical baseline

The table below reproduces the last recorded portfolio snapshot. It is a **June 22, 2026 planning baseline**, repeated in the July 20 report, and has not been updated for 189 days. It is useful for prioritizing follow-up, not for declaring current schedule or cost status. [2] [3]

| Project | ID | Last recorded phase | % complete | Last recorded schedule variance | Last recorded cost variance | Days since update | Required current-week confirmation |
| :--- | :--- | :--- | ---: | :--- | :--- | ---: | :--- |
| Project Alpha | A-001 | Closeout | 99% | 4 days ahead of baseline | +0.4% | 189 | Certificate of occupancy, client acceptance, punch-list balance, final account, handover archive |
| Project Bravo | B-002 | On Track | 85% | 2 days ahead of baseline | -0.2% | 189 | Finish-work progress, material availability, forecast completion date |
| Project Delta | D-004 | On Track | 55% | 1 day ahead of baseline | -0.4% | 189 | Framing progress, approved changes, remaining contingency |
| Project Echo | E-005 | On Track | 30% | On baseline | +0.1% | 189 | Resolution of the prior coordination risk and current critical-path status |
| Project Foxtrot | F-006 | Initiation | 10% | On baseline | 0.0% | 189 | Mobilization, foundation readiness, permit prerequisites |

Because all five rows are 189 days old, portfolio-level percent complete, schedule variance, and cost variance are **not rated** for December 22–28. More than six months after the June 22 baseline, any of these projects could plausibly have finished, slipped, or changed scope, and the record cannot distinguish between those outcomes. The December 21 report asked for a confirmed schedule for the year-end hold; no dated notice of holiday shutdowns, crew availability, or inspection calendars was located this week either.

### 2.2 Delivery pipeline — current repository evidence

Unlike the project portfolio, the software delivery pipeline has current, verifiable state. This week it shows no new work: no branch was pushed and no pull request was opened or updated after December 24. It does show two CI re-runs on December 24 and a fifth open pull request.

| Item | State | Opened | Age on Dec 28 | Mergeability and checks | Evidence | Next decision |
| :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| PR #7 — WPR-2026-12-21 addenda, Essex live permit lane, schedule governance, gate scorecard | Open, ready | Dec 21, 2026 | 7 days | `MERGEABLE` / `CLEAN`; build `SUCCESS`; no review decision | 804 additions, 0 deletions; 21 new verifier tests pass locally and in CI [17] | Owner to review and merge or close; merging moves the Essex run log and gate verifier into `main` |
| PR #6 — staged Stephanie.ai scorecard v0.1 | Draft | Dec 19, 2026 | 9 days | `MERGEABLE` / `CLEAN`; build `SUCCESS`; no review decision | 19 new tests; 3 reconciliation gates listed in the body [16] | Owner to name a reviewer, resolve or defer the three reconciliation gates |
| PR #4 — canonical governance checker | Open | Jul 21, 2026 | 160 days | `MERGEABLE` / `CLEAN`; governance check and build `SUCCESS`; no review decision | Unchanged since December 21 [12] | Reconcile the gate definition and record a merge-or-close decision |
| PR #3 — Hermes channel drivers | Open | Jul 18, 2026 | 163 days | `MERGEABLE` / `CLEAN`; build `SUCCESS`; no review decision | CI re-run December 24 (run 51625894526), successful [15] | Review, merge, or close with a recorded rationale |
| PR #2 — Stephanie.ai voice launch gate | Draft | May 9, 2026 | 233 days | `MERGEABLE` / `CLEAN`; build `SUCCESS`; no review decision | Unchanged [14] | Confirm scope and owner, or close |

**PR #7 content assessment.** PR #7 is an append-only addition of five files: an addendum to the December 21 report (Section 5.5 Essex live permit lane and Appendix C schedule governance), the uncommitted December 14 remediation roadmap, the read-only `verify_gates.py` verifier, its JSON output for December 21 (0 of 7, exit 1), and `tests/test_verify_gates.py`. The December 24 commit tightened the G3 and G4 checks to test branch targeting, reviewer access, and reporter scope. The work is well-formed and governed — read-only checks, explicit evidence labels, and no application code changed — but it is the deliverable of the report cycle that ended a week ago, and it is still unreviewed. Until it merges, the Essex run log and the gate scorecard are not part of the official reporting record on `main`; this report therefore reproduces them and cites the branch.

The delivery-pipeline conclusion is therefore weaker than last week. New work is not flowing at all, and older work is not being decided. Five pull requests are now open, all mergeable and green, none reviewed.

### 2.3 Execution controls

| Execution-control item | Current-week evidence | Status | Required owner action |
| :--- | :--- | :--- | :--- |
| Schedule update | No dated schedule export located | Not rated | Publish a current look-ahead and critical-path variance for each active project |
| Cost-to-complete update | No dated job-cost or forecast-at-completion export located | Not rated | Reconcile committed cost, change orders, contingency, and forecast margin |
| Risk and constraint register | No dated risk or RFI register located | Not rated | Record each constraint with an accountable owner and due date |
| Resource plan | No dated labor, equipment, or procurement plan located | Not rated | Validate crew loading and long-lead procurement against the current schedule |
| Year-end schedule hold | No dated notice of holiday shutdowns, crew availability, or inspection calendars located | Not rated | Record which projects ran December 24–January 1 and which inspections occurred before December 31 |
| Year-end close and W-2/1099 payroll | No dated payroll, AP cutoff, or close checklist located | Not rated | Confirm payroll tax deposits, 1099 vendor setup, and year-end AP cutoff for active subcontractors |
| 2027 reporting baseline | No dated 2027 plan or budget located | Not rated | Set the January 4, 2027 source-pack cycle and the first quarterly target reset |

The last two rows are new. With the reporting year closing on January 4, 2027, the first report of the new year is also the natural place to reset targets, confirm who publishes, and close the December source-pack gap. The December 21 request to schedule inspections before December 31 has no recorded response; if any inspection depended on municipal offices, that window closes this week.

### 2.4 Portfolio and permit continuity

Two project identities and five earlier permits still have no recorded disposition between the March 23 and June 22 reporting periods. These are data-integrity questions, not performance conclusions, but they affect portfolio counts, trend comparisons, and permit compliance rates. [13]

| Identity | March 23 record | June 22 record | Disposition as of Dec 28 |
| :--- | :--- | :--- | :--- |
| Project Golf | G-007, initiated, 5% complete | Not listed | Not recorded (280 days) |
| Project Echo | Not listed | E-005, on track, 30% complete | Not recorded |
| P-1023, P-1024, P-1026, P-1027, P-1028 | Approved | Not listed | Not recorded |

Project Golf's disappearance and Project Echo's appearance may reflect a closeout, a rename, a merger, or a new award; no record establishes which. Until reconciled, portfolio and permit counts should be treated as identity-inconsistent across periods.

### 2.5 Week-over-week movement

The most informative comparison is again not between projects but between reports. Every operational measure aged exactly seven days, none advanced, and the delivery pipeline added a fifth open pull request without resolving any.

| Measure | Dec 21 value | Dec 28 value | Change | Interpretation |
| :--- | ---: | ---: | ---: | :--- |
| Portfolio baseline age | 182 days | 189 days | +7 | No refresh |
| Project permit register age | 182 days | 189 days | +7 | No refresh |
| Permit monitor dataset age | 274 days | 281 days | +7 | No refresh |
| P-1034 days since submission | 186 days | 193 days | +7 | No disposition |
| Project Alpha closeout age | 182 days | 189 days | +7 | No evidence |
| Project Charlie closeout age | 273 days | 280 days | +7 | No evidence |
| Maximum open PR age | 226 days | 233 days | +7 | No decision |
| Open pull requests | 4 | 5 | +1 | PR #7 added December 21; none resolved |
| Days since last non-report commit to `main` | 38 days | 44 days | +6 | No substantive change on `main` since November 14 |
| CI runs during the reporting period | 1 | 2 | +1 | Both December 24, both `pull_request`; none on `main` |
| Remediation gates passed | 0 of 7 | 0 of 7 | 0 | No change since the roadmap was written |
| Weekly reports in the last 22 weeks | 3 | 4 | +1 | Cadence sustained through the holiday week |
| Substantive acceptance criteria met | 1 of 8 (procedural) | 1 of 8 (procedural) | 0 | No substantive follow-through |

The uniformity is now the dominant pattern: ten of twelve measures aged, one added an undecided item, and only the report count moved in the intended direction.

---

## 3. Financial Management

### 3.1 Portfolio financial baseline

The figures below preserve the last recorded financial baseline and separate it from the unverified current week. At the June 22 source date, the recorded margin exceeded the 16% target by 7.0 percentage points, positive cash flow exceeded the \$1.5M target by \$1.1M, and cost variance was 1.8 percentage points inside the 2.0% threshold. Those calculations describe June 22 only. [2] [3]

| Financial metric | Stated target | Last recorded value (June 22) | Variance to target at source date | Current-week actual | Control status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Portfolio profit margin | 16.0% | 23.0% | +7.0 percentage points | Not available | Historical baseline; 189 days old |
| Positive cash flow | > \$1.5M | +\$2.6M | +\$1.1M | Not available | Historical baseline; 189 days old |
| Portfolio cost variance | < 2.0% | 0.2% | 1.8 points within tolerance | Not available | Historical baseline; 189 days old |
| Milestone billing accuracy | 98% | No June 22 value recorded | N/A | Not available | Not rated; source feed required |
| Accounts receivable aging | Current-age buckets | No dated aging report located | N/A | Not available | Not rated; source feed required |
| Committed-cost coverage | 100% of commitments reconciled | No dated commitment register located | N/A | Not available | Not rated; source feed required |

At the baseline date, three of the six financial controls — milestone billing accuracy, accounts receivable aging, and committed-cost coverage — had no recorded value. No current-week value exists for any of the six controls. A six-month-old cash-flow surplus should not be read as a current cash position at year end, when progress billings, retainage releases, subcontractor pay applications, and payroll tax deadlines concentrate into the final business days of the calendar year.

### 3.2 Revenue-ledger controls

PR #5 introduced a construction-only revenue rail with database-enforced controls. The controls are verified in the migration and design documentation; they were not exercised by live transactions in this reporting week, and the merge is now 45 days old. No PR or commit this week touches the revenue schema; the G6 (`revenue_reporter` migration) and G7 (export manifest) gates still fail in the verifier. [7] [8]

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
| Least-privilege reporting identity | A dedicated `revenue_reporter` role or restricted key for read-only exports | Not present | **Missing** (gate G6) |
| Export validation | A dated export manifest with row counts and totals that reconcile to the dashboard view | Not present | **Missing** (gate G7) |
| Live-mode readiness | Live webhook endpoint and live restricted key are configured only with explicit approval | `REVENUE_PIPELINE.md` go-live section | Pending; not configured |
| Test-data cleanup | Remove test job `TEST-0001` before any live operation | `REVENUE_PIPELINE.md` go-live section | Pending |

### 3.3 Financial reporting access

No revenue-ledger values were available for this report. The access condition is unchanged from December 7 through December 21, and this week's check confirms the same diagnosis. [7]

| Access path | Check performed | Result on Dec 28 | Consequence |
| :--- | :--- | :--- | :--- |
| Stripe balance and invoices | Read-only `GET /v1/balance` and `GET /v1/invoices` with the configured credential | HTTP 401 on both; message "Invalid API Key provided: fb659e…" | Cash, billing, and payment status cannot be reported |
| Stripe credential format | Prefix and length inspection of the configured credential | Prefix `fb659ead`; 36 characters; no standard Stripe prefix (`sk_test_`, `sk_live_`, `rk_test_`, `rk_live_`, or `pk_`) | The configured value is not a Stripe API key; the fix is provisioning, not renewal |
| Supabase project listing | Session connector `list_projects` | Only `nobleport-command` (ref `bjotslibzvdtxnccrbpq`, us-east-1), status `INACTIVE`, created October 19, 2026 | Revenue schema and ledger values cannot be reached |
| Revenue-ledger export | Repository and connector search | No export located | Contract value, invoiced, collected, approvals, and open invoices are all unavailable |
| Portfolio finance baseline | Repository report dated June 22 | 189 days old | Historical context only; not a current actual |

Consequently, contract value, invoiced amount, collected amount, approvals awaiting action, open invoices, and payment status are all **NOT AVAILABLE**. The December 21 recommendation to provision a valid read-only restricted key and confirm the revenue project reference had a December 23 target; no fix date or owner is recorded. The immediate financial recommendation for the January 4 report is unchanged: provision a read-only `rk_test_` key for reporting validation, confirm the revenue project reference `iugtaainttnnbawnvfpl` or its successor, and issue a dated portfolio forecast that reconciles job-cost detail to general-ledger cash, accounts payable, accounts receivable, unbilled revenue, approved and pending change orders, contingencies, and retainage. Each material variance should carry a management explanation.

### 3.4 Financial control conclusion

The financial layer cannot be rated for the week. The 23.0% margin, \$2.6M positive cash flow, and 0.2% cost variance are historical facts about June 22, not current performance. The revenue ledger remains a control-design achievement, but 45 days after merge it has produced no reportable value, no live transaction, and no export, and its two least-privilege and export-validation gates fail in the verifier.

---

## 4. Project Monitoring and Communication

### 4.1 Runtime verification

The supervisor described in the repository README was started locally on December 28 and its three operational endpoints were queried. [10] This verifies the contract of the service; it does not verify production availability, production data, or production traffic.

| Check | Response | Interpretation |
| :--- | :--- | :--- |
| `GET /health` | HTTP 200; `{"status":"ok","version":"0.1.0","checkpoint_backend":"database_url is not postgres"}` | Process healthy; the project checkpointer is in use because `DATABASE_URL` is not a Postgres URL. This is a local configuration, not the production configuration. |
| `GET /ready` | HTTP 200; `{"ready":true,"db":true,"redis":null,"detail":{"redis":"not configured (REDIS_URL unset) — skipping check"}}` | Database reachable; Redis event bus disabled. Event publishing is inactive in this instance. |
| `GET /metrics/gates` | HTTP 200; `{"metrics":{}}` | Endpoint contract works, but the sample count is zero in the local database. This confirms instrumentation exists; it is not evidence of production latency or traffic. |

The responses are identical to December 14 and December 21 in structure and values. That is consistent with a stable contract, and it is also a reminder that no production instance has been observed in any of the four restored reports.

### 4.2 Delivery and operational monitoring

| Monitoring control | Expected evidence | Current-week status | Recommended cadence |
| :--- | :--- | :--- | :--- |
| CI on `main` | Dated workflow run and conclusion | No run on `main` December 22–28; last two runs December 24 both `pull_request` (PR #7 and PR #3), successful [10] | At least one code-verification run per week, including the weekly report commit |
| Scheduled verification | Workflow with a `schedule` trigger | Workflow triggers only on `push` to `main` and `pull_request` to `main`; no scheduled trigger exists | Add a weekly scheduled run that captures `/health`, `/ready`, `/metrics/gates`, and the gate scorecard |
| Pull-request review | Review decision and merge/close record | Five open PRs (#2, #3, #4, #6, #7); no review decision on any | Review every open PR at least monthly; escalate beyond 30 days |
| Merge protection | Active ruleset or branch protection requiring review and the `build` check | Ruleset `stephrule` (id 16172903) created May 9, 2026, **enforcement disabled**; branch protection absent (HTTP 404) | Re-enable the ruleset with one required approval and the `build` check, or document an exception (gate G3) |
| Issue intake | Open/closed issue register | No issues recorded; every recommendation from the last two reports untracked | Use labeled issues for every corrective action in this report (gate G2) |
| Production telemetry | Dated `/health`, `/ready`, `/metrics/gates` export | Not available | Capture at the start of each reporting day and retain with the weekly report |
| Essex live permit alerts | Dated run log, coverage ledger, notification receipts | REPORTED run log Dec 17–20 in the external workspace; not re-executed here; no entry after Dec 20 | Daily run; publish a weekly coverage and receipt summary into `reports/permits/` |
| Stakeholder distribution | Dated project summary and recipient log | No recipient log located | Daily exception digest; weekly executive summary |
| RFI management | Open/closed RFI register with aging | No RFI register located | Review unresolved RFIs daily; escalate at the project response target |
| Field exceptions | Safety, quality, schedule, and procurement exception log | No exception log located | Assign one owner, due date, and closure evidence per exception |
| Stephanie.ai oversight and distribution | Dated review, distribution, or acknowledgment record | No dated record located | Record the oversight and distribution trail with each weekly report |

> **Control standard:** A monitoring capability should not be reported as achieved performance without a dated operational output. The endpoint responses above demonstrate capacity, not production health.

The communication record remains thin and one-way. This report is the only recurring stakeholder artifact in the repository. No distribution list, acknowledgment log, or escalation record exists, and zero GitHub issues were opened for the recommendations in the prior report. The Essex lane is the exception: it is a working outbound alert channel to the owner, and it shows that dated delivery receipts are practical for this program.

### 4.3 Reporting cadence

The repository now contains thirteen weekly reports in 2026. The cadence has two material breaks: 91 days between March 23 and June 22, and 133 days between July 27 and December 7. This report sustains the restoration for a fourth consecutive cycle; it does not erase the missing weeks.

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
| December 21, 2026 | 7 days | Published |
| December 28, 2026 (this report) | 7 days | Published |

The seven-day standard was met in 9 of the 12 intervals that have a predecessor (75.0%), the best ratio of the restored record. Two intervals — 91 and 133 days — account for the missing cycles. The report count since July 27 is now 4 in 22 weeks (18.2%), up from 14.3%. The December 14 recommendation to name a primary publisher, a backup, and a Friday 12:00 ET cut-off still has no recorded evidence. All four restored reports have been published on Mondays around 14:05–14:15 UTC (9:05–9:15 ET), so the cut-off is functionally in place but not formally assigned.

---

## 5. PermitStream Compliance

### 5.1 Project permit register — historical baseline

The last recorded project permit register is dated June 22, 2026. It has not been re-verified with any permitting authority for this report. The P-1034 item remains the priority: it was recorded as submitted on June 18 and has had no recorded disposition for 193 days, eleven days past its December 17 response deadline and seven days past the December 24 escalation target. [1]

| Permit ID | Project | Permit type | Last status | Last date | Days since event | Verified Dec 28 |
| :--- | :--- | :--- | :--- | :--- | ---: | :--- |
| P-1029 | D-004 | Framing | Approved | Mar 21, 2026 approval | 282 | Not verified |
| P-1030 | F-006 | Building | Approved | Apr 10, 2026 approval | 262 | Not verified |
| P-1031 | E-005 | Foundation | Approved | Apr 15, 2026 approval | 257 | Not verified |
| P-1032 | B-002 | Electrical Final | Approved | May 20, 2026 approval | 222 | Not verified |
| P-1033 | D-004 | Mechanical | Approved | Jun 5, 2026 approval | 206 | Not verified |
| P-1034 | E-005 | Framing | Submitted | Jun 18, 2026 submission | 193 | **Priority: obtain disposition** |

At the last record the register contained five approved permits and one submitted permit; no rejected or expired permit was recorded. Expiration dates, conditions, inspection results, and revision history were not tracked, so the register cannot support a full compliance determination even if refreshed. P-1034 has now been the top permit exception for four consecutive reports (172, 179, 186, and 193 days). The December 21 recommendation to contact the jurisdiction in writing before the holiday closure has no recorded response, and the recommended inspection-before-December-31 window has one business day left.

### 5.2 Permit monitor dataset — historical and simulated

| Item | Value | Basis |
| :--- | :--- | :--- |
| Records in dataset | 145 | `reports/permits/permits_2026-03-22.json` |
| Total recorded valuation | \$158,209,185 | Sum of dataset values |
| Dataset age | 281 days | Snapshot dated March 22, 2026 |
| Municipality coverage | 30 of 34 (88.2%) | Dataset count against roster |
| Municipalities with zero records | Georgetown, Lynn, Marblehead, Salem | Roster comparison |
| Records with status "Issued" | 145 of 145 (100%) | Dataset count |
| Records with square footage | 14 of 145 (9.7%) | Non-null `sq_ft` count |

All 145 records still carry an issued date equal to the snapshot date, which is consistent with generation at fetch time and not with a real municipal register. The December 18 decision on whether to isolate this dataset or connect an authoritative feed has passed without a recorded decision in the repository; the Essex live lane (Section 5.5) is the first step toward a real feed but does not replace this decision.

### 5.3 Data-quality findings

| Finding | Observation | Consequence |
| :--- | :--- | :--- |
| Municipality coverage gap | Georgetown, Lynn, Marblehead, and Salem have zero records | The generator simulates "realistic gaps"; not evidence that those towns issued no permits |
| Square-footage incompleteness | 131 of 145 records (90.3%) have no `sq_ft` value | Valuation-per-square-foot benchmarking is not reliable |
| Uniform status and dates | All records are "Issued" on March 22, 2026; no approval dates | Processing time and first-pass approval rate cannot be computed |
| Synthetic provenance | Deterministic MD5-seeded generation in `scripts/fetch_permits.py` | The dataset cannot support a compliance or market claim |
| Staleness | Dataset is 281 days old; no refresh in the period | Even as a demonstration, the snapshot no longer describes current conditions |
| Isolation decision overdue | December 18 decision not recorded | The simulated dataset remains in the reporting path and must be excluded manually from every compliance statement |

### 5.4 PermitStream control assessment

| Control | Current assessment | Required remediation |
| :--- | :--- | :--- |
| Current project permit register | Not available; last entry June 22 | Synchronize jurisdiction, permit number, status, submission, approval, expiration, inspection, conditions, and owner data |
| First-pass approval rate | Not available | Calculate only from authority-confirmed submissions and dispositions |
| Processing-time KPI | Not available | Measure from actual submission and authority decision timestamps |
| Disposition tracking | P-1034 has no recorded disposition for 193 days | Obtain the jurisdiction's written disposition, record the escalation, and schedule any inspection before December 31 |
| Permit data provenance | Synthetic repository dataset identified | Keep demonstration data out of production reports; label every non-authoritative output |
| Authority response receipts | PR #7 verifier and Essex lane receipts offer templates | Record each authority response with a digest and date |
| Coverage | 30 of 34 municipalities in a simulated run; 11 of 34 live in the Essex lane | Replace simulation with authoritative feeds before reporting coverage as a KPI |

### 5.5 Essex County live permit lane — REPORTED

> Evidence class **REPORTED**: the figures below come from the run logs and commit history of the separate Essex permit-monitor workspace (tasks `66Ai8AQqXLBfmcmrk4GmLo` and `UnLF6xTUrsWLLxwxBhh7A2`), as recorded in the PR #7 addendum. That workspace is not part of this repository, this report did not re-execute its runs, and no run is recorded after December 20, 2026. Nothing here is a VERIFIED production figure.

| Run date | New permits | HIGH permits | Notes |
| :--- | ---: | ---: | :--- |
| Dec 17 (enablement, 18:36 UTC) | 53 | 4 | Four HIGH DMs and a catch-up digest accepted; state file grew from 834 to 1,623 records |
| Dec 18 (14:15 UTC) | 20 | 5 | All five HIGH were in Lynn |
| Dec 19 (12:49 UTC) | 25 | 0 | Digest built but left `PENDING_SEND` |
| Dec 20 (12:05 UTC) | 0 | 0 | Every digest marked `NONE_DUE` |
| Dec 21–27 | Not recorded | Not recorded | No run entry in the addendum; cause (holiday suspension or gap) not recorded |
| **Dec 17–20 total** | **98** | **9** | Latest local commit `790dc88` dated December 20; 35 passing tests in its own workspace |

Coverage remains partial. Eleven of 34 Essex County municipalities were live at the last run: Lynn, Nahant, Georgetown, Groveland, Hamilton, Merrimac, Newbury, Rowley, Topsfield, Wenham, and West Newbury. Twenty-three were `NOT_CONNECTED`, and none failed. The countywide new-permit count for the week is **UNKNOWN**, not zero, and no count for December 21–27 exists. Three owner decisions have been open since December 17: (1) whether to exclude inspection, certificate-of-occupancy, void, and street-opening permits from the alert stream; (2) who should receive digest email and from which sender address; (3) whether to add Slack, SMS, or webhook channels. The addendum and verifier that carry this log have been waiting in PR #7 since December 21.

---

## 6. Key Performance Indicators

### 6.1 Business KPIs

The framework remains valid, but current-week actuals must not be inferred from older reports. "Not available" is a control finding, not a zero value.

| Category | KPI | Target | Latest recorded value (June 22) | Current-week actual | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Financial** | Portfolio profit margin | 16.0% | 23.0% | Not available | Data refresh required (189 days) |
| **Financial** | Portfolio cost variance | < 2.0% | 0.2% | Not available | Data refresh required (189 days) |
| **Financial** | Positive cash flow | > \$1.5M | +\$2.6M | Not available | Data refresh required (189 days) |
| **Operational** | Schedule variance | < 5 days | 1.0 day | Not available | Data refresh required (189 days) |
| **Operational** | RFI turnaround time | 48 hours | 28 hours | Not available | Data refresh required (189 days) |
| **Operational** | Permit first-pass approval rate | 95% | 100% | Not available | Requires authority-confirmed dataset |
| **Operational** | Essex lane daily run completion | 7 of 7 days | N/A | Not recorded (4 days recorded Dec 17–20) | Not rated; holiday run schedule unrecorded |
| **Operational** | Essex municipality coverage | 34 of 34 | N/A | 11 of 34 (REPORTED) | NOT MET |
| **Safety** | Lost Time Injury Frequency Rate | < 0.5 | 0.05 | Not available | Safety log and labor-hours source required |
| **Safety** | Safety inspection compliance rate | 100% | 100% | Not available | Dated inspection record required |
| **Quality** | Defect rate | < 1.0% | 0.2% | Not available | QA/QC inspection data required |
| **Quality** | Rework rate | < 2.0% | 0.6% | Not available | Cost-code and QA/QC source required |

### 6.2 System and delivery KPIs — verified actuals

These are the only KPIs in this report with a current, dated actual. They measure the platform and its delivery process, not the construction portfolio. The targets shown are the management standards applied in this report; they are not historical contractual commitments.

| Category | KPI | Target | Actual on Dec 28 | Status |
| :--- | :--- | :--- | :--- | :--- |
| **System** | Test pass rate, `main` | 100% | 100% (31 of 31, 0.93 s) | MET |
| **System** | Test pass rate, PR #7 branch | 100% | 100% (52 of 52, 1.10 s) | MET |
| **System** | API liveness | HTTP 200 | HTTP 200 | MET |
| **System** | Readiness (database) | `true` | `true` | MET |
| **System** | CI success, last 15 runs | 100% | 100% | MET |
| **System** | CI cadence | At least one code-verification run per week | 2 (both Dec 24, `pull_request`); none on `main` | MET (pull-request triggered only) |
| **System** | Scheduled verification run | Weekly `schedule` trigger | No `schedule` trigger in workflow | NOT MET |
| **Delivery** | Commits during reporting period | At least one substantive commit | 0 | NOT MET |
| **Delivery** | Open pull-request age, maximum | 14 days | 233 days (PR #2) | NOT MET |
| **Delivery** | Open pull requests with a review decision | 100% | 0 of 5 | NOT MET |
| **Reporting** | Portfolio-source freshness | 7 days or less | 189 days | NOT MET |
| **Reporting** | Permit-source freshness | 7 days or less | 281 days (monitor); 8 days (Essex lane) | NOT MET |
| **Reporting** | Weekly report cadence | One per week | 4 consecutive on-time reports; 4 of 22 weeks (18.2%) | PARTIAL |
| **Data quality** | Permit records with square footage populated | 100% | 9.7% | NOT MET |
| **Control** | Remediation gates passed | 7 of 7 | 0 of 7 | NOT MET |
| **Control** | Acceptance criteria follow-through | 100% | 1 of 8 | NOT MET |
| **Control** | Recommendations tracked in issues | 100% | 0 of the 12 December 21 recommendations | NOT MET |
| **Control** | Merge protection enforced | Active ruleset | Disabled ruleset; no branch protection | NOT MET |
| **Staged-work governance** | Staged metrics labeled and unclaimed | 100% | 5 of 5 STAGED, 0 LIVE claims, human approval gate documented | MET |

### 6.3 Control follow-through scorecard

| Control | Target | Actual on Dec 28 | Status |
| :--- | :--- | :--- | :--- |
| A1 — Recorded owner-level decision for every open item | 100% | 0 recorded; 0 issues | NOT MET |
| A2 — Six business domains sourced within 7 days or signed deferral | 6 of 6 | 0 of 6 | NOT MET |
| A3 — P-1034 authority disposition or written escalation | 1 of 1 | 0 of 1 (193 days since submission) | NOT MET |
| A4 — Project Alpha closeout evidence complete or gap documented | 1 of 1 | 0 of 1 | NOT MET |
| A5 — Permit-data isolation or authoritative-feed decision recorded | 1 of 1 | 0 of 1; Essex lane live but external | NOT MET |
| A6 — Merge-or-close decision on PRs #2, #3, #4, #6 (and #7) | 4 of 4 (+1) | 0 of 5 | NOT MET |
| A7 — CI run for report commit and endpoint snapshots attached | 1 of 1 | 1 of 1 (endpoints verified locally; CI on push) | MET |
| A8 — Read-only revenue export or documented blocker with fix date and owner | 1 of 1 | 0 of 1 (HTTP 401; no fix date or owner) | NOT MET |
| G1–G7 — December 14 remediation gates | 7 of 7 | 0 of 7 | NOT MET |

### 6.4 KPI commentary

The business KPI layer is **not reportable** for this week: ten of the twelve business metrics lack a current source, and the two Essex permit KPIs are REPORTED or unrecorded rather than verified. The system layer remains strong on correctness (tests, liveness, readiness, CI success). The delivery layer is weak: no commits, no review decisions, and the oldest open pull request is now 233 days old. The control layer is the weakest: one of eight acceptance criteria and zero of seven remediation gates are met, and the only met criterion is procedural. The pattern is unchanged in substance: the platform works when exercised, the Essex lane works when run, but the operating rhythm produces a report without producing the data the report requires, and it has not yet produced a single tracked corrective action.

---

## 7. Challenges and Recommendations

### 7.1 Status of December 21 recommendations and acceptance criteria

| # | December 21 recommendation / criterion | Due | Status on Dec 28 | Evidence |
| ---: | :--- | :--- | :--- | :--- |
| 1 | Recorded owner-level decision for every open item; open one GitHub issue per decision | Dec 22 | **NOT MET** | 0 issues; no decision record |
| 2 | Publish the controlled weekly source pack (Appendix B), signed by each project manager and the controls lead | Dec 23 | **NOT MET** | 0 source packs; 0 commits to `main` December 22–28 |
| 3 | Contact the jurisdiction in writing for P-1034; record the escalation; schedule any inspection before December 31 | Dec 24 | **NOT MET** | 193 days since submission; no escalation record |
| 4 | Verify Project Alpha closeout evidence (CO, punch list, lien waivers, warranties, as-builts, O&M, final account, client acceptance) | Dec 23 | **NOT MET** | 189 days since last record; no evidence |
| 5 | Reconcile Project Golf and Project Echo continuity and the five earlier permits | Dec 23 | **NOT MET** | No disposition recorded |
| 6 | Decide whether to isolate the simulated permit data or connect an authoritative feed, and record it in a commit | Dec 23 | **NOT MET** in repository; **PARTIAL** in practice | Essex live lane running externally (REPORTED); no decision commit |
| 7 | Provision a valid read-only Stripe key, confirm the revenue project, export `revenue.dashboard` | Dec 23 | **NOT MET** | HTTP 401 again; credential prefix `fb659ead` is not Stripe-format |
| 8 | Record a merge-or-close decision for PRs #2, #3, #4; resolve or defer PR #6 gates | Dec 28 | **NOT MET** | 0 decisions; PR #7 added December 21 |
| 9 | Add a weekly `schedule` trigger and retain endpoint output with the report | Dec 28 | **PARTIAL** | Endpoint snapshots attached to this report and the report-commit CI runs; workflow still has no `schedule` trigger |
| 10 | Name a primary publisher and backup; enforce the Friday 12:00 ET cut-off | Dec 24 | **PARTIAL** | Fourth consecutive on-time report, published Monday ~09:05–09:15 ET; no named publisher or backup on record |
| 11 | Resolve PR #6 reconciliation gates against the original files | Dec 28 | **NOT MET** | PR #6 unchanged since December 19 |
| 12 | Keep the arithmetic check (Section 2.5) as a standing pre-publication step | Dec 28 | **MET** | Section 2.5 recomputed from dates this week; no correction required |

Eight recommendations are unmet, three are partial, and one is met. Two consecutive reports have now recorded the same unmet recommendations with no owner of record, which is the definition of an open control loop. The recommendations of the two most recent reports now total twenty-seven items, with zero tracked issues.

### 7.2 New and carried-forward challenges

| Priority | Challenge | Operational implication | Recommendation | Accountable role | Target timing |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Critical | Two consecutive cycles with zero tracked corrective actions and 0 of 7 remediation gates | Management reporting continues without current project, cost, cash, safety, quality, or RFI data, and no corrective action has an owner of record | Hold a 60-minute owner working session in the first week of January; for each open item record one of three decisions — deliver by a new date, delegate to a named owner, or formally close with rationale; open one labeled GitHub issue per decision and write `reports/actions/CONTROL_OWNER.md` (gate G1) | Michael F. O'Rourke (Owner) / Operations Manager | Jan 4, 2027 |
| Critical | No current project, financial, safety, quality, or RFI data (189 days, more than six months) | Delivery, cash, margin, safety, and quality cannot be assessed, including the year-end close position | Publish the 2026 year-end close source pack and the first 2027 weekly source pack (Appendix B), signed by each project manager and the project-controls lead | Project Controls Lead | Jan 6, 2027 |
| Critical | Permit P-1034 has no recorded disposition for 193 days | Project Echo's framing sequence may be constrained by an unresolved permit; the December 31 inspection window closes this week | Contact the jurisdiction in writing today, record the escalation and response, and obtain the written disposition; if a decision is pending, record the authority's stated date | Project Echo Manager / Permit Coordinator | Dec 31, 2026 |
| Critical | Financial reporting credential is not a Stripe-formatted key; revenue project unreachable | All cash, billing, and payment reporting is blocked; year-end AR/AP position unknown | Provision a read-only restricted key (a `rk_test_` key is sufficient for validation), confirm the revenue project reference, add the `revenue_reporter` migration (G6), and export `revenue.dashboard` with a dated manifest (G7) | Finance Systems Lead | Jan 6, 2027 |
| High | Project Alpha closeout unverified for 189 days | Retention, final billing, warranty, and client acceptance remain open; 2026 revenue recognition may depend on it | Verify certificate of occupancy, final inspection, punch list, lien waivers, warranties, as-builts, O&M manuals, final account, and client acceptance; if Alpha was complete in June, document why retention was not released | Project Alpha Manager | Jan 6, 2027 |
| High | Five open pull requests, none reviewed; PR #7 carries the Essex log and gate verifier | Undecided changes accumulate; the official reporting record on `main` lacks the live permit lane and scorecard | Merge or close PRs #2, #3, #4; merge PR #7 after review; name a reviewer for PR #6 and resolve or defer its three reconciliation gates | Engineering Lead | Jan 6, 2027 |
| High | Merge protection disabled (`stephrule` enforcement off); single collaborator | Any push to `main`, including automated ones, lands without review; the governance gate is advisory only | Re-enable the ruleset requiring a pull request, one approval, and the `build` check, or write an exception record naming a second reviewer (G3, G4) | Repository Owner | Jan 6, 2027 |
| Medium | Essex live lane has no recorded run December 21–27; three owner decisions open since December 17 | The countywide count for the holiday week is unknown, not zero; alert volume and channel policy remain undefined | Confirm the holiday run schedule, resume daily runs, record the three decisions, and publish a weekly Essex coverage and receipt summary into `reports/permits/` | PermitStream Product Owner | Jan 4, 2027 |
| Medium | Permit monitor dataset is synthetic and 281 days old | The dataset cannot substantiate compliance, coverage, or market opportunity | Keep the simulation out of the reporting path in a recorded commit; treat the Essex lane as the authoritative feed as municipalities connect | PermitStream Product Owner | Jan 6, 2027 |
| Medium | No scheduled verification run; gate scorecard must be re-run by hand | Gate status can silently drift between reports | Add a weekly `schedule` trigger to the workflow and commit the scorecard output with the report | Platform Operations Lead | Jan 6, 2027 |
| Medium | Reporting cadence is four cycles old after a 161-day gap; publisher unnamed | A single missed January cycle would return the record to its prior state | Name a primary publisher and a backup for January 4, 2027, and publish by Friday, January 1, 12:00 ET, or declare January 4 as the published date | Operations Manager | Jan 1, 2027 |
| Low | Project Golf and Echo continuity unrecorded | Portfolio counts and trend comparisons are inconsistent across periods | Confirm whether Golf was closed, merged, renamed, or removed; record Echo's initiation; reconcile the five earlier permits | Operations Manager | Jan 6, 2027 |

The recommended sequence is to secure the owner-level decision on the control loop first, because every other row depends on someone owning it; close the permit and inspection window before December 31; restore authoritative data and financial access second; validate the outstanding closeout exposures third; and resolve delivery-pipeline hygiene (PRs and merge protection) last. Reversing that order would produce faster-looking reports built on weaker evidence.

### 7.3 Next-cycle acceptance criteria (WPR-2027-01-04)

1. `reports/actions/CONTROL_OWNER.md` exists, names an owner and deputy for each open domain, and is committed.
2. At least one labeled, assigned, and dated GitHub issue exists per open recommendation, and the issue register is non-empty.
3. The 2026 year-end close source pack for all six business domains is delivered and dated within seven days of January 4, or a signed deferral with a new date is recorded.
4. Permit P-1034 has a recorded authority disposition, the authority's stated decision date, or a written escalation with a named owner.
5. Project Alpha closeout evidence is complete, or the missing items are documented with dates and owners.
6. The Essex lane's run log for December 21–January 3 is published in `reports/permits/`, with coverage and receipt evidence, or a suspension is recorded with a resume date.
7. Each open pull request (#2, #3, #4, #6, #7) has a merge-or-close decision with a date and rationale.
8. A CI run for the weekly report commit is recorded, the three runtime endpoint snapshots are attached, and the gate scorecard output is committed with the report.
9. Merge protection is active (ruleset enabled) or an exception is recorded, and the verifier reflects it.
10. A read-only revenue-ledger export is available with a valid credential, or the access blocker is documented with a fix date and an accountable owner.

Criterion 8 is retained because it is the only one that has been met in the last two cycles. Criteria 1, 6, and 9 are new for the year boundary.

### 7.4 Rating sensitivity

- A recorded owner decision and a committed `CONTROL_OWNER.md` would move control follow-through from **red** toward **amber** even before the underlying work is complete, because it establishes accountability and would clear gate G1.
- A complete year-end source pack would let the January 4 report move financial, schedule, safety, and quality KPIs from **not available** to actual, target, variance, and trend.
- A recorded P-1034 disposition or escalation, plus the Essex lane's weekly log published in `reports/permits/`, would move permit compliance from **unrated** to amber or green, depending on the authority response.
- A valid read-only key and a `revenue.dashboard` export with a manifest would move cash, billing, and receivables from **unavailable** to reportable and clear gates G6 and G7.
- Merging PR #7 would move the Essex run log and gate verifier from branch evidence to the official record, and merging or closing PRs #2–#4 would move the delivery pipeline from **amber** to **green**.
- Enabling the ruleset with the `build` check would clear gate G3 and make every future change to `main`, including this report, reviewable.

---

## 8. Project Closeout

The latest portfolio record placed Project Alpha in closeout at 99% complete and stated that final inspections had passed, a certificate of occupancy had been issued, and the digital handover package was being compiled. That record is dated June 22 and has not been independently refreshed. Project Charlie's closeout was described as validated in the March 23 report, but no current evidence is available. [2] [13]

| Project / closeout item | Last recorded condition | Age | Status on Dec 28 | Required confirmation |
| :--- | :--- | ---: | :--- | :--- |
| Project Alpha | 99% complete; final inspections and certificate of occupancy reportedly complete; handover package in progress | 189 days | Not verified | Final client acceptance, punch-list closure, final account, warranties, as-builts, O&M manuals, lien waivers, archive location |
| Project Charlie | Closeout documentation reportedly validated; client satisfaction 4.9 of 5.0 | 280 days | Not verified | Warranty register, client-satisfaction record, and archival retention |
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

Project Alpha's 99% record is now more than six months old. If the June 22 statement was accurate, Alpha should have been complete for months, which would make retention release, final billing, and warranty start dates overdue; if it was not, the schedule has been unmanaged for half a year. The record does not allow the organization to distinguish between those two very different outcomes. The year-end close adds a third question: if Alpha's final payment or retention was received in 2026, it should appear in the revenue ledger, which this report cannot read.

> **Closeout control requirement:** No project should be marked complete solely on percent complete or an anticipated milestone. Completion should require dated evidence of inspections, authority approvals, commercial reconciliation, contractual deliverables, client acceptance, and controlled document archiving.

---

## Appendix A — Verification evidence log

| # | Check | Method | Result | Timestamp (UTC) |
| ---: | :--- | :--- | :--- | :--- |
| 1 | Repository history | `git log --all`; `git fetch origin` | 25 commits on `main`; `main` last commit `197db65` on 2026-12-21; 0 commits December 22–28 on any branch; 9 branches | 2026-12-28 14:04 |
| 2 | CI history | `gh run list --limit 20` | Last 15 of 15 runs successful; latest 51625900488 and 51625894526 (both PR events) on 2026-12-24; none on `main` December 22–28; workflow has no `schedule` trigger | 2026-12-28 14:03 |
| 3 | Pull requests | `gh pr view` for #2, #3, #4, #5, #6, #7 | #7 open `MERGEABLE`/`CLEAN`, build `SUCCESS`, no review; #6 draft `MERGEABLE`/`CLEAN`; #2, #3, #4 open, `MERGEABLE`/`CLEAN`; #5 merged | 2026-12-28 14:05 |
| 4 | Issues | `gh issue list --state all` | Zero open and zero closed issues | 2026-12-28 14:03 |
| 5 | Branch rules | `GET /rulesets`, `/branches/main/protection`, `/collaborators` | Ruleset `stephrule` (16172903) enforcement `disabled`; protection HTTP 404; 1 collaborator | 2026-12-28 14:05 |
| 6 | Test suite, `main` | `.venv/bin/python -m pytest -q` (Python 3.12.3) | 31 passed, 0 failed, 1 warning, 0.93 s | 2026-12-28 14:04 |
| 7 | Test suite, PR #7 branch | `pytest -q` in a worktree of `origin/reports/wpr-2026-12-21` | 52 passed, 0 failed, 1 warning, 1.10 s | 2026-12-28 14:04 |
| 8 | Remediation-gate scorecard | `python3 verify_gates.py --json` (from PR #7 branch; read-only) | 0 of 7 passed, 0 exceptions, exit 1; output at `reports/weekly/assets/gate_scorecard_2026-12-28.json` | 2026-12-28 14:04 |
| 9 | Application start | `.venv/bin/uvicorn app.api.app:app --host 127.0.0.1 --port 8011` | Startup complete; listening | 2026-12-28 14:05 |
| 10 | Liveness | `GET /health` | HTTP 200; status ok; version 0.1.0; checkpointer reports non-Postgres database URL | 2026-12-28 14:05 |
| 11 | Readiness | `GET /ready` | HTTP 200; ready true; database true; Redis null (not configured) | 2026-12-28 14:05 |
| 12 | Gate metrics | `GET /metrics/gates` | HTTP 200; `{"metrics":{}}`; zero samples in the local database | 2026-12-28 14:05 |
| 13 | Stripe reporting access | Read-only `GET /v1/balance` and `/v1/invoices`; credential prefix and length inspection | HTTP 401; "Invalid API Key provided: fb659e…"; 36 characters; prefix not Stripe-format | 2026-12-28 14:05 |
| 14 | Supabase project access | Session connector `list_projects` | Only `nobleport-command` visible, status `INACTIVE`; revenue project not reachable | 2026-12-28 14:04 |
| 15 | PR #7 addendum content | Branch diff against `main`; `gate_scorecard_2026-12-21.json` | 804 additions, 0 deletions; 0 of 7 gates on December 21; Essex lane REPORTED, 98 permits and 9 HIGH for Dec 17–20 | 2026-12-28 14:04 |
| 16 | Reporting cadence and ages | Date arithmetic against report inventory | 13 reports in 2026; 9 of 12 intervals at 7 days; 4 consecutive on-time | 2026-12-28 14:06 |
| 17 | CI run for this report | GitHub Actions on push of this report's commit | Run 52311705688 completed successfully (commit `3cb7138`, `push` event) | 2026-12-28 14:08 |

## Appendix B — Required weekly source pack

| Data domain | Minimum fields | Accountable owner | Due |
| :--- | :--- | :--- | :--- |
| Project status | Project ID, baseline finish, forecast finish, percent complete, schedule variance, next milestone, top constraint | Each project manager | Wednesday 12:00 ET |
| Job cost | Committed cost, actual cost, estimate to complete, estimate at completion, contingency, approved and pending change orders | Project Controls Lead | Wednesday 12:00 ET |
| Cash and billing | Bank balance, AR aging, AP aging, retainage, 13-week cash forecast, milestone billing status | Finance Lead | Wednesday 12:00 ET |
| Safety | Man-hours, recordable incidents, lost-time cases, inspections completed, open corrective actions | Safety Officer | Wednesday 12:00 ET |
| Quality | Inspections completed, defects, rework cost, open punch items, closure evidence | Quality Lead | Wednesday 12:00 ET |
| RFI and change | Open and closed counts, aging, cost impact, schedule impact, responsible party | Project Engineer | Wednesday 12:00 ET |
| Project permits | Jurisdiction, permit number, type, status, submission date, approval date, expiration, inspection, conditions | Permit Coordinator | Wednesday 12:00 ET |
| Essex live lane | Run dates, new and HIGH permits, coverage ledger, notification receipts, open decisions | PermitStream Product Owner | Friday 12:00 ET |
| Closeout | Checklist status, certificate of occupancy, punch list, lien waivers, warranties, as-builts, O&M, final account, client acceptance | Project Manager | Wednesday 12:00 ET |
| System | `/health`, `/ready`, `/metrics/gates`, gate scorecard output, test pass rate, CI status | Platform Operations Lead | Wednesday 12:00 ET |

The first pack of 2027 is due Wednesday, December 30, 2026, 12:00 ET, so that the year-end close is included before the January 4 report. The Operations Manager should confirm the date when naming the publisher (Section 7.1).

## References

1. [Weekly Progress Report — December 21, 2026 (prior report)](weekly_progress_report_2026-12-21.md)
2. [Weekly Progress Report — June 22, 2026 (origin of portfolio baseline)](weekly_progress_report_2026-06-22.md)
3. [Weekly Progress Report — July 20, 2026 (portfolio baseline repeated)](weekly_progress_report_2026-07-20.md)
4. [Weekly Progress Report — July 27, 2026](weekly_progress_report_2026-07-27.md)
5. [Permit monitoring dataset — March 22, 2026](../permits/permits_2026-03-22.json)
6. [Processed permit-priority summary — March 22, 2026](../permits/processed_2026-03-22.json)
7. [NoblePort construction revenue pipeline — design and operating rules](../../supabase/revenue/REVENUE_PIPELINE.md)
8. [Revenue ledger schema, controls, and audit chain](../../supabase/revenue/migrations/20261113000000_revenue_ledger.sql)
9. [NoblePort repository README — audit-first supervisor architecture](../../README.md)
10. [CI workflow — flake8 and pytest](../../.github/workflows/python-app.yml)
11. [Gate scorecard output — December 28, 2026](assets/gate_scorecard_2026-12-28.json)
12. [PR #4 — canonical governance checker](https://github.com/gcagentgit/nobleport/pull/4)
13. [Weekly Progress Report — March 23, 2026 (Project Charlie closeout baseline)](weekly_progress_report_2026-03-23.md)
14. [PR #2 — Stephanie.ai Live Voice Launch Gate v1](https://github.com/gcagentgit/nobleport/pull/2)
15. [PR #3 — Hermes channel drivers behind a governed gateway](https://github.com/gcagentgit/nobleport/pull/3)
16. [PR #6 — staged Stephanie.ai scorecard v0.1, ExpandedCoverage tests, and run provenance schema](https://github.com/gcagentgit/nobleport/pull/6)
17. [PR #7 — WPR-2026-12-21 addenda: Essex live permit lane, schedule governance, gate scorecard](https://github.com/gcagentgit/nobleport/pull/7)
18. [PR #7 branch — Essex live permit lane addendum, Section 5.5](https://github.com/gcagentgit/nobleport/blob/reports/wpr-2026-12-21/reports/weekly/weekly_progress_report_2026-12-21.md)
19. [PR #7 branch — remediation roadmap dated December 14, 2026](https://github.com/gcagentgit/nobleport/blob/reports/wpr-2026-12-21/reports/analysis/remediation_roadmap_2026-12-14.md)
20. [PR #7 branch — read-only remediation-gate verifier](https://github.com/gcagentgit/nobleport/blob/reports/wpr-2026-12-21/reports/analysis/assets/verify_gates.py)

---

<sub>Report control: generated by the Haven't.ai Construction Operations Manager Sub-Agent from dated repository, CI, API, and connector evidence on December 28, 2026. No figure is a production actual unless labeled VERIFIED. Human review and approval are required before any distribution outside NoblePort Systems.</sub>
