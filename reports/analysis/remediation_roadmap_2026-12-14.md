# Remediation Roadmap: Seven Gates and a Fail-Open Main Branch, Closed Before December 21

**Prepared for:** Michael, NoblePort Systems  
**Prepared by:** Manus AI  
**Date:** December 14, 2026  
**Baseline cut-off:** December 14, 2026 21:10 ET  
**Deadline:** Monday, December 21, 2026, 09:00 ET — the next scheduled run  
**Status:** Draft for approval. This document plans changes; it does not apply them.

<div style="page-break-inside: avoid; text-align: center;">
<img src="assets/remediation_roadmap_timeline.png" alt="Remediation timeline from December 15 to the December 21 cycle" style="width: 100%;">
<p><em>Figure 1. Work windows, gate closures, and the three human decisions between December 15 and the December 21 cycle. G1–G7 are defined in the gate table; D1–D3 are the decisions only a person can make.</em></p>
</div>

## The deadline and what it requires

The weekly schedule runs on cron `0 0 9 * * 1` in `America/New_York`. Its next run is Monday, December 21, 2026 at 09:00 ET. That gives six days from this baseline to close seven gates and replace a fail-open branch rule.

Four things must be true before that run. All seven gates must pass in `verify_gates.py`. The `main` ruleset must be active and must block a probe merge. The revenue export must exist with a verified SHA-256. The schedule prompt must run the verifier and refuse to publish without current evidence. Anything less leaves the next report describing the same gaps in better prose.

Two items on this plan cannot be completed by the agent. Someone has to accept the reviewer role (D1), and someone has to identify the organization that owns the revenue Supabase project (D2). Both are decisions about authority, not technical work. If either slips, the honest outcome is an amber or red gate with an owner and a date, not a green scorecard.

## Baseline, re-checked at 21:10 ET

The repository state matches the December 14 drill. The schedule still has one active run, `runMode: ask_user`, `connectorAccounts: {}`, and a report-only prompt. The repository still has zero issues, one collaborator, no CODEOWNERS, and no protection on `main`.

| Gate | Baseline at 21:10 ET | Closure test | Evidence |
| :--- | :--- | :--- | :--- |
| G1 Incident ownership | No named control owner | `verify_gates.py` G1 reads a signed designation with assign, close, and escalate authority | Drill scorecard; E1 |
| G2 Action record | 0 issues; 10 recommendations untracked | 10 issues labeled `action` with an assignee and a `Due:` date | E2, E8 |
| G3 Merge protection | Protection endpoint returns HTTP 404; `stephrule` is disabled with only `deletion` and `non_fast_forward` | Active default-branch ruleset requires a PR, one approval, and the `build` check | E3 |
| G4 Independent review | One collaborator, no CODEOWNERS, 0 review requests on 3 open PRs | Two human collaborators, or a documented solo-maintainer exception (amber) | E3, E4 |
| G5 Revenue project ownership | Revenue project `iugtaainttnnbawnvfpl` returns permission denied | Ownership record with project ref, organization, owner, URL, and a verification no older than 7 days | E10, E12 |
| G6 Least-privilege reporting | `service_role` only; no reporting role or RPC | Migration defines `revenue_reporter` with execute-only access to a security-definer snapshot | E11 |
| G7 Export validation | No export script, dated export, row count, or hash | Manifest with `exported_at`, `source_project_ref`, `row_count`, `sha256`; hash matches the CSV | E5, E11 |

### The branch-protection gaps in detail

Five separate gaps sit behind G3 and G4. Fixing one does not fix the others.

| Gap | Current state | Target |
| :--- | :--- | :--- |
| No rule on `main` | Branch protection API returns HTTP 404 | One active ruleset targeting `~DEFAULT_BRANCH` |
| Disabled ruleset | `stephrule` (ID 16172903) has `enforcement: disabled` and empty ref conditions | Same ruleset, `enforcement: active`, conditions set |
| No merge requirements | Rules are only `deletion` and `non_fast_forward` | `pull_request` with one approval, code-owner review, thread resolution; `required_status_checks` |
| No required checks | `build` runs on every PR but nothing requires it | `build` required and pinned to GitHub Actions (app ID 15368) |
| No reviewer capacity | One collaborator (`gcagentgit`, admin); no CODEOWNERS; 0 review requests | Second human, or a signed exception with cooling-off and post-merge review |

Two corrections matter before anyone writes the ruleset. The required check context is `build`, the job name, not "Python application", the workflow display name. A rule requiring the display name would never be satisfied and would block every merge. The `Governance checker` workflow exists only on the PR #4 branch, where its job is `governance`; requiring it now would also deadlock `main`. Add it only after PR #4 merges.

The repository is public, so classic branch protection and rulesets are both available. Use the existing ruleset rather than classic protection. Rulesets support evaluate mode, which logs the merges that would have been blocked before anything is enforced, and they keep the bypass list in one auditable object.

## The critical path

G1 must close before G2, because an issue without a named owner is a note, not an action. G2 must close before G3 and G4, because a merge rule without an action record gives reviewers nothing to reference. G5 must close before G6, because a reporting role cannot be created on a project the account cannot reach. G6 must close before G7, because the export needs a read-only principal to run as. The schedule re-charter depends on G1, G2, and G7, because the prompt must name an owner, open issues, and attach an export.

The dates below follow that order and match the drill's metric calendar: G1 on December 15, G2 on December 16, G3 and G4 on December 17, and G5 through G7 on December 18.

## Workstream 1 — Accountability and traceability (G1, G2)

**A1. Sign the control owner designation by December 15, 12:00 ET.** Create `reports/actions/CONTROL_OWNER.md` with four fields: name, authority, scope, and effective date. The authority line must contain assign, close, and escalate. The agent can prepare the file; Michael writes the name and date. A role title without a person does not satisfy G1.

**A2. Add the issue template by December 15.** Create `.github/ISSUE_TEMPLATE/action.yml` with required fields: problem statement, owner, due date, acceptance evidence, containment plan, and dependency. This keeps every future action record complete without a second review step.

**A3. Create 10 issues by December 16, 12:00 ET.** One issue per December 7 recommendation, each labeled `action`, each assigned, each carrying a `Due: YYYY-MM-DD` line in the body. The ten definitions are in Appendix A.

The weekly report assigns roles such as Operations Manager and Finance Systems Lead. Those roles are not staffed today. Until they are, the control owner is the accountable human for every issue, and the role name records the intended owner. An issue assigned to a role with no person behind it fails the G2 test.

**A4. Create the action register by December 16.** `reports/actions/register.md` lists every action, owner, due date, status, and evidence link. The issues are the record; the register is the weekly review view. Update it in the same commit as each status change.

**A5. Add the pull request template by December 16.** Require what changed, why, test evidence, risk, rollback, and the issue it closes. The three open PRs show what happens without it: none has an assignee, a label, or a review request.

## Workstream 2 — Merge enforcement (G3, G4)

### D1. Reviewer decision, December 15, 17:00 ET

**Path A, preferred.** Invite a second human with write access by 09:00 ET on December 15 and have them accept by 17:00 ET on December 16. The agent commits as `gcagentgit`; the second account approves those pull requests. GitHub does not let an author approve their own PR, so this account must be a different person or a separate identity controlled by Michael.

**Path B, fallback.** If no second account can accept by December 16, sign `reports/actions/SOLO_MAINTAINER_EXCEPTION.md` with three terms: a 24-hour cooling-off before any solo merge, a named post-merge reviewer, and a review window of 24 hours after the merge. Set required approvals to 0 in the ruleset and keep the PR, checks, and thread-resolution requirements. G3 and G4 then both report `EXCEPTION`. Path B closes the direct-push gap but not the approval gap, so the scorecard caps at 5 of 7. The RCA's acceptance criteria allow the signed exception; the gate scorecard still marks it amber because no independent approval exists.

Do not set required approvals to 1 before Path A is confirmed. With one account, that setting blocks every merge, including the fixes this roadmap needs.

### D1 outcome and the ruleset

Update the existing ruleset rather than creating a parallel one. The payload is in `reports/analysis/assets/ruleset_main_control.json`.

| Rule | Setting | Why |
| :--- | :--- | :--- |
| `deletion` | Keep | Prevents branch deletion |
| `non_fast_forward` | Keep | Prevents force pushes |
| `pull_request` | 1 approval (0 under Path B, which reports G3 as amber), dismiss stale reviews, code-owner review, resolve threads | Blocks direct merges and stale approvals |
| `required_status_checks` | `build`, app 15368, strict off | Blocks merges with failing or missing CI without forcing constant rebases |
| Conditions | `~DEFAULT_BRANCH` | Protects `main` only |
| Bypass actors | None | No silent admin path; the admin can still edit the ruleset if recovery is needed |

### Activation sequence

Run the ruleset in evaluate mode for one day before enforcing it. Evaluate mode records what would have been blocked and changes nothing.

```bash
R=repos/gcagentgit/nobleport/rulesets/16172903
P=reports/analysis/assets/ruleset_main_control.json

# 1. Record the current state (December 16, before any change)
gh api "$R" > /tmp/stephrule_before.json

# 2. Evaluate mode (December 16): log would-be violations, block nothing
jq '.enforcement = "evaluate"' "$P" | gh api -X PUT "$R" --input -

# 3. Activate (December 17, after CODEOWNERS is on main)
gh api -X PUT "$R" --input "$P"
```

Before step 3, land `.github/CODEOWNERS` on `main`. List the second human first for `.github/`, `app/`, `supabase/revenue/`, `reports/weekly/`, and `scripts/`. Never list the agent account as the only code owner, because it cannot approve its own pull requests.

### Probe protocol, December 17

The probe proves the rule works before the next report depends on it. Record every output in `reports/analysis/evidence/ruleset_probe_2026-12-17.md`.

```bash
# Direct push to main must be rejected
git switch main && git pull
git commit --allow-empty -m "test: direct push probe"
git push origin HEAD:main          # expect rejection (protected branch)
git reset --hard origin/main

# A pull request must be blocked until approved and green
git switch -c probe/ruleset-2026-12-17
git commit --allow-empty -m "test: ruleset probe"
git push -u origin probe/ruleset-2026-12-17
gh pr create -t "test: ruleset probe" -b "Probe for G3. Do not merge."
gh pr merge --merge               # expect refusal: review required or check pending
```

Then approve as the second human, wait for `build` to pass, and merge or close the probe. Either outcome is acceptable; the blocked attempt is the evidence. Delete the probe branch afterwards.

### Recovery if the ruleset locks the repository

The admin can always edit the ruleset, even when it blocks merges. If a merge is impossible and the reviewer is unavailable, disable enforcement, record the reason in the action register, complete the merge under the Path B exception, and re-enable enforcement the same day.

```bash
# Same $R and $P as above
jq '.enforcement = "disabled"' "$P" | gh api -X PUT "$R" --input -
```

## Workstream 3 — Financial read path (G5, G6, G7)

### D2. Revenue project ownership, December 17, 12:00 ET

The connected Supabase account lists one organization, `gcagentgit's Org`, and one project, `nobleport-command`, which is inactive. The revenue project `iugtaainttnnbawnvfpl` returns permission denied, and a random project ID returns the same error. That pattern means the account cannot see the project at all, not that the project is missing.

Record the answer in `reports/analysis/evidence/revenue_project_ownership.md`: project ref, organization, owner, URL, and the date the access was verified. If the project belongs to another organization, connect that account or transfer the project. If nobody can identify the owner, gates G5–G7 stay open (red) and A7 carries the blocker with a date.

### G6. Read-only reporting principal

Save this migration as `supabase/revenue/migrations/20261217000000_revenue_reporter.sql` and apply it in the revenue project. The role has no password in the migration; set it out of band from the secret manager and store the connection string as `REVENUE_DATABASE_URL`.

```sql
create role revenue_reporter noinherit login
  password null connection limit 5;
grant usage on schema revenue to revenue_reporter;

create or replace function revenue.reporting_snapshot()
returns setof revenue.dashboard
language sql
security definer
set search_path = ''
as $$ select * from revenue.dashboard $$;

revoke all on function revenue.reporting_snapshot()
  from public, anon, authenticated;
grant execute on function revenue.reporting_snapshot() to revenue_reporter;
```

The reporter gets execute on one function and nothing else. It cannot read `stripe_events` or `audit_events`, cannot write, and does not use `service_role`. The `set search_path = ''` clause forces fully qualified names and closes the usual security-definer injection path.

### G7. Export and manifest

`scripts/export_revenue.py` connects as `revenue_reporter`, calls `reporting_snapshot()`, and writes two files: an aggregate CSV and a JSON manifest with `exported_at`, `source_project_ref`, `row_count`, `sha256`, and `file`. It fails closed on a connection error or a schema mismatch, and it treats zero rows as a valid result that must be reported as "connected, zero rows."

Add four tests before the first run: empty result, one row, connection failure, and schema mismatch. Run the first export on December 18 and commit the manifest and CSV under `reports/evidence/`.

The repository is public. Export aggregates only: project counts, invoice totals, status counts. No customer names, email addresses, Stripe event payloads, or raw invoice lines belong in the file.

## Workstream 4 — Re-charter the schedule before it runs again

The December 21 run will use the current prompt, which asks for a report and nothing else. Even with seven green gates, that run would publish a report that never checks them. Replace the detail and playbook by December 20, 17:00 ET, after Michael approves the text.

Draft detail for `manus-config schedule update` on schedule `Ty8orLVg9Stvv4e4krngEA`:

```text
Before publishing the weekly report:
1. Run `python3 reports/analysis/assets/verify_gates.py --json`
   and place the gate scorecard directly after the executive summary.
2. Run `python3 scripts/export_revenue.py` and attach the manifest
   (exported_at, source_project_ref, row_count, sha256).
   If the export fails, record "blocked, action A7" with the issue link.
   Never write "unavailable" without an action.
3. Every new recommendation must be a GitHub issue with an assignee,
   a `Due: YYYY-MM-DD` line, acceptance evidence, and the `action`
   label before it appears in the report.
4. Do not publish if any source is older than 7 days. Publish a
   blocked status with the named owner instead.
5. Keep the eight required sections: executive summary, planning and
   execution, financial management, monitoring and communication,
   PermitStream compliance, KPIs, challenges and recommendations,
   and closeout.
```

Keep `runMode: ask_user` until two consecutive cycles publish with all gates green. The schedule still has `connectorAccounts: {}`; bind the GitHub connector in the same update, and confirm the binding with `manus-config schedule status` afterwards.

## Workstream 5 — Verification and the dry run

`reports/analysis/assets/verify_gates.py` is the acceptance test for this roadmap. It reads GitHub through `gh` for G2–G4 and repository evidence for G1 and G5–G7. Any check that cannot run returns `ERROR`, which fails closed. It exits 0 only at 7 of 7.

| Gate | What the verifier reads | Pass rule |
| :--- | :--- | :--- |
| G1 | `reports/actions/CONTROL_OWNER.md` | Name, scope, assign/close/escalate authority, and an effective date |
| G2 | GitHub issues | At least 10 with the `action` label, an assignee, and a `Due:` date |
| G3 | Active ruleset or classic protection | PR, one approval, and the `build` context |
| G4 | Collaborators or exception file | Two humans, or a signed exception (`EXCEPTION`, amber) |
| G5 | Ownership record | Five fields, verification no older than 7 days |
| G6 | Revenue migration | Role, security definer, pinned `search_path`, execute grant, function revoke, no write grant |
| G7 | Export manifest and CSV | Four fields, matching SHA-256, export no older than 7 days |

Run against this baseline, the verifier reports 0 of 7. That output is the starting score, not a failure of the tool.

Run it at every checkpoint: December 16 (expect 1 or 2 of 7), December 17 (4 or 5), December 18 (7, or the amber count), and December 19 (repeatable). Attach the JSON output to the December 21 report.

The dry run on December 19 and 20 rehearses the whole cycle. Produce a rehearsal report on a branch, open it as a pull request, watch `build` run, approve it as the second human, merge it, and confirm the verifier output is unchanged. The rehearsal report should use the new schedule prompt. If the prompt cannot produce the eight sections plus the scorecard, fix the prompt before December 21, not after.

## Daily plan

| Date | Deliverable by 17:00 ET | Gates | Human action |
| :--- | :--- | :--- | :--- |
| Tue Dec 15 | Signed control owner file; 10 issues; action register; issue and PR templates; reviewer invited | G1 | Sign the designation; confirm the reviewer handle |
| Wed Dec 16 | CODEOWNERS on `main`; ruleset in evaluate mode; would-be violations reviewed | G2 | Reviewer accepts the invitation |
| Thu Dec 17 | Ruleset active; probe recorded; revenue ownership record | G3, G4, G5 | Approve activation; confirm the revenue organization |
| Fri Dec 18 | Reporter role and RPC applied; export script, tests, first export and manifest | G6, G7 | Apply the migration; store the password and connection string |
| Sat Dec 19 | Dry-run verifier; rehearsal report on a branch | 7 of 7 or amber count | None |
| Sun Dec 20 | Rehearsal PR merged through the protected branch; schedule prompt updated; 17:00 go/no-go | Cycle readiness | Approve the schedule text; decide go or no-go |
| Mon Dec 21 | 09:00 scheduled run; report with scorecard and export; 10:00 post-run review | — | Approve publication |

## Risks and decision points

| Risk | Impact | Mitigation |
| :--- | :--- | :--- |
| No second human accepts by December 16 | G3 and G4 are amber; the scorecard caps at 5 of 7 | Start the invitation December 15; fall back to the signed exception and keep PR and check requirements |
| Revenue project owner cannot be identified | G5–G7 stay open; the report has no financial export | Record the owner contact and transfer path in A7; report "blocked, action A7" with a date |
| Wrong required check | Every merge blocks | Require `build`, verified from the check-run API; prove it with the probe PR |
| Ruleset locks the repository | No merges until recovery | No bypass actors; documented disable command; admin edits the ruleset |
| Export leaks customer data in a public repository | Privacy and compliance exposure | Aggregate-only export; review the CSV before commit; no raw Stripe payloads |
| Schedule prompt change breaks the report | The cycle publishes a malformed report | Rehearse the prompt on December 19–20; keep `runMode: ask_user` |
| Action register decays after the cycle | Gates drift back to red | Weekly 30-minute control review; 3/7/14-day escalation SLA |

Three decisions are due on fixed dates. D1 on December 15 at 17:00 ET determines whether G3 can require an approval. D2 on December 17 at 12:00 ET determines whether G5–G7 can be built this week. D3 on December 20 at 17:00 ET determines whether the December 21 run uses the new prompt. If a decision is not made by its date, the plan continues on the fallback path and the affected gate is reported amber.

## Stop rules and out of scope

This roadmap does not authorize a live-mode change, a production deployment, a payment, a `service_role` reporting path, a credential rotation without a named owner, or a merge of PRs #2, #3, and #4. Those PRs need their own decisions under A9. The roadmap also does not create approvals or signoffs; every signature line in the artifacts is for a person to complete.

No gate is reported green on intent. A gate is green only when the verifier passes it, and the verifier output is attached to the report that claims it.

## Document control

| Field | Value |
| :--- | :--- |
| Document | Remediation roadmap: seven gates and the branch-protection gap |
| Version | 1.0 draft for approval |
| Prepared for | Michael, NoblePort Systems, by Manus AI |
| Baseline and deadline | December 14, 2026 21:10 ET; deadline December 21, 09:00 ET |
| Repository | `gcagentgit/nobleport`, `main` |
| Sources | E1–E14 from the root-cause analysis; E15–E17 below |
| Status | Not applied. No repository, ruleset, credential, or schedule change was made. |

### Related artifacts

[Root-cause analysis](root_cause_analysis_2026-12-14.md) · [Tabletop incident drill](tabletop_incident_drill_2026-12-14.md) · [December 14 weekly report](../weekly/weekly_progress_report_2026-12-14.md) · [Ruleset payload](assets/ruleset_main_control.json) · [Gate verifier](assets/verify_gates.py) · [Timeline source](assets/make_roadmap_timeline.py)

### Evidence addendum, December 14, 21:10 ET

- **E15, ruleset:** `stephrule` is disabled, with only `deletion` and `non_fast_forward`, no ref conditions, and no bypass actors.
- **E16, checks:** `build` succeeds on `main` under GitHub Actions (app 15368); `python-app.yml` runs on push and PR to `main`; `governance` exists only on the PR #4 branch.
- **E17, repository:** public; 0 issues; 5 PRs (3 open); one admin collaborator; no CODEOWNERS.

## Appendix A. The ten issue definitions

| ID | Issue (December 7 source) | Due date | Evidence |
| :--- | :--- | :--- | :--- |
| A1 | Reinstate the weekly cycle with a named publisher and Friday 12:00 ET cut-off (7.1 #1, met) | Dec 15 | Publisher named in `CONTROL_OWNER.md`; issue closed with report links |
| A2 | Publish the controlled weekly source pack, signed by each domain (7.1 #2) | Dec 18 | Signed source pack committed |
| A3 | Obtain and record the jurisdiction's disposition for permit P-1034 (7.1 #3) | Dec 17 | Written disposition attached |
| A4 | Verify Project Alpha closeout evidence (7.1 #4) | Dec 18 | Document checklist with dates |
| A5 | Reconcile Project Golf and Project Echo continuity and five permits (7.1 #5) | Dec 18 | Reconciliation table |
| A6 | Isolate simulated permit data or connect an authoritative feed (7.1 #6) | Dec 18 | Decision record and `SIMULATED` label |
| A7 | Restore read-only revenue reporting and export the dashboard weekly (7.1 #7) | Dec 18 | Export manifest linked (G5–G7) |
| A8 | Complete the revenue-ledger go-live checklist with human approval (7.1 #8) | Jan 15 | Signed checklist; no live invoice before closure |
| A9 | Record a merge-or-close decision for each open pull request (7.1 #9) | Dec 18 | Decision comment on PRs #2, #3, #4 |
| A10 | Add a scheduled weekly verification run and retain endpoint artifacts (7.1 #10) | Dec 21 | Workflow run and retained artifacts |
