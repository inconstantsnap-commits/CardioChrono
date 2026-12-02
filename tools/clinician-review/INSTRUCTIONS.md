# CardioChrono clinician questionnaire — deployment handoff

**Draft v0.1.0 · Issue #35 · Zac / Kalyani review required before collection**

This package contains 20 clinical multiple-choice questions, five per page, a five-field reviewer profile, optional comments, Back/Next navigation and a receipt. The scenarios are hypothetical review vignettes based on the existing CardioChrono protocol, not real patient data or released benchmark fixtures. There is no answer key in the form. Actual source-based case review (#16) remains separate; a template for concise verified case cards is included.

## 0. Architecture and approval gate

Clinician browser → HTTPS Cloudflare Worker → GitHub Contents API → **dedicated private response repository** → restricted offline JSON/CSV review.

Source code can live in public CardioChrono. Responses must never be pushed there. GitHub Pages alone cannot securely write to GitHub without exposing a credential; this uses a server-side Worker. Clinicians need only the HTTPS link and invitation code, not GitHub or Cloudflare accounts. The deployer needs both accounts. Free tiers may be suitable for a small pilot subject to provider quotas and terms; no cost guarantee.

Before collecting real names/emails, obtain the applicable institutional determination for this expert-review activity (including whether IRB review is needed), and confirm approval for storing identifiable clinician responses in GitHub and processing them via Cloudflare. Agree on purpose, retention, access list, withdrawal procedure and contact. Names/emails are personal data even though patient data are prohibited. Git history and backups may retain deleted files; do not promise immediate permanent erasure. If not approved, use an approved institutional form/data store instead. This app does not establish institutional compliance or HIPAA guarantees.

## 1. Zac: add the package as a reviewed contribution

Unzip the archive. In a clean local clone of `inconstantsnap-commits/CardioChrono`:

```bash
git fetch origin
git switch -c feat/issue-35-clinician-questionnaire origin/main
mkdir -p tools/clinician-review
# Change path if necessary
cp -R ~/Downloads/CardioChrono-Clinician-Review/. tools/clinician-review/
cd tools/clinician-review
node --version                 # Node.js 22 recommended
python3 --version              # Python 3.10+ for export
node --test tests/worker.test.mjs
node scripts/preview.mjs
```

Open http://localhost:8787 in a browser. Preview cannot submit. Complete the form with dummy values, check Next/Back, optional comments and phone display; stop with Ctrl+C. Review `docs/questionnaire.json` and `docs/REVIEW-PROTOCOL.md`. Confirm clinical wording and named guideline references before launch. If questions change, update `src/survey.mjs` AND `docs/questionnaire.json`, bump the survey version, rerun tests. Use the same approved version for all reviewers in a batch.

```bash
cd ../..
git status --short
git add tools/clinician-review
git diff --cached --check
git commit -m "feat: add independent clinician questionnaire [#35]"
git push -u origin feat/issue-35-clinician-questionnaire
gh pr create --base main --head feat/issue-35-clinician-questionnaire \
  --title "Add independent clinician review questionnaire" \
  --body "Refs #35, #29, #36. Draft form, restricted JSON collection and CSV export. Collection disabled by default; clinical and institutional approval pending."
```

Use `Refs`, not `Closes`: the form alone does not satisfy the issue. Kalyani cross-reviews. Zac receives contribution credit for actual integration, review and deployment; record ChatGPT assistance in #36. Do not claim it was written without AI assistance.

## 2. Create a private data repository (authorized account)

```bash
gh auth status
gh repo create CardioChrono-Clinical-Responses --private --add-readme
# Replace OWNER with the authenticated owner
 gh repo view OWNER/CardioChrono-Clinical-Responses --json nameWithOwner,visibility,defaultBranchRef
```

Confirm `visibility` is `PRIVATE` and default branch `main`. In repository Settings → Collaborators grant only approved review personnel access. No Muse/Charlie/other external AI access to this repository. Do not make it public, fork publicly, publish artifacts or copy contents to the main repository. Do not store other projects there. Avoid Actions in the data repository unless needed and approved. Keep public code and private data clones separate.

## 3. Create a narrowly scoped GitHub credential

At https://github.com/settings/personal-access-tokens/new create a fine-grained personal access token with short expiry, selecting ONLY the private `CardioChrono-Clinical-Responses` repository; repository permissions **Contents: Read and write**, Metadata: Read (typically automatic). No organization-wide scope, workflow, administration or public project access. Token owner must have write access. Organization policies may require approval. Do not commit it, send it to an AI or embed it in client code. Revoke after collection; rotate if compromised.

Official docs: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens and https://docs.github.com/en/rest/repos/contents#create-or-update-file-contents

## 4. Deploy web form (disabled by default)

Zac needs an approved Cloudflare account. In the package directory:

```bash
npx wrangler --version
npx wrangler login
cp wrangler.toml wrangler.local.toml
```

Edit **wrangler.local.toml** (ignored by Git): set a unique `name` if needed, `DATA_REPO = "OWNER/CardioChrono-Clinical-Responses"`, `REVIEW_CONTACT` to the approved contact, `RETENTION_NOTICE` to the approved specific retention/access/withdrawal notice (no placeholders). Leave `COLLECTION_ENABLED = "false"`. No token or invite code in this file.

```bash
npx wrangler deploy --config wrangler.local.toml
npx wrangler secret put GITHUB_TOKEN --config wrangler.local.toml
npx wrangler secret put INVITE_CODE --config wrangler.local.toml
```

Enter token when prompted. For invitation code generate a random string at least 16 characters (e.g. `openssl rand -hex 16` in a private terminal), enter it when prompted, and distribute only to invited reviewers separately from public link. Shared code is not strong authentication; configure provider-side abuse/rate limits as appropriate and monitor the small pilot. No built-in rate limiter or identity verification. No personal data or credentials saved in browser localStorage; reload loses unfinished answers.

Open the HTTPS URL printed by Wrangler. Form should say Preview only. Official docs: https://developers.cloudflare.com/workers/wrangler/commands/ and https://developers.cloudflare.com/workers/configuration/secrets/ . App and API share an origin; destination privacy is checked before each write. Requires consent, valid code, all answers (including unsure/outside expertise), valid version and contact fields.

## 5. Go-live and smoke test (only after approval)

After clinical review sign-off and approved notice, privacy and retention plan, set `COLLECTION_ENABLED = "true"` in `wrangler.local.toml`, then:

```bash
npx wrangler deploy --config wrangler.local.toml
```

Before sending to clinicians, submit one dummy review with name `TEST REVIEW - EXCLUDE`, email `test-review@example.org`; choose arbitrary answers. Confirm receipt and exactly one `responses/<receipt-uuid>.json` in the private repo. Verify no token, invite code or patient details in record or commit message. Try wrong code (must reject), Back/Next, phone view. If error, do not share. Retry with same answers; receipt is an idempotency key for the same browser session. Reload starts a new receipt, so duplicates need human review. Record and exclude dummy receipt(s) from analysis; Git history retains test commit. Prefer separate approved staging repo. Offline tests mock GitHub; live deployment has not been performed by ChatGPT.

Share deployed URL and code privately using `docs/INVITATION.md`. Track the two recruiting groups separately if needed, without putting identifiers in public code. Estimate 6–10 minutes is not measured; time the dummy test and adjust invitation wording.

## 6. Retrieve and export

Every successful submission writes one JSON file in private repo; no shared CSV append race. Random receipt ID and server receipt timestamp (not clinical availability time). No automatic scoring or publication. Success returned only after GitHub confirms creation or verifies an identical prior receipt.

On an approved restricted machine, outside the public clone:

```bash
gh repo clone OWNER/CardioChrono-Clinical-Responses ~/private-clinical-responses
# Later:
git -C ~/private-clinical-responses pull --ff-only
# Run from tools/clinician-review (or extracted package root):
python3 scripts/export_responses.py \
  --responses ~/private-clinical-responses/responses \
  --out ~/clinical-review-export-001
```

Output: `responses_wide.csv` (one row/respondent), `responses_long.csv` (one row/question/response), `option_counts.csv`, `summary.json`. Default excludes name/email/free text but retains receipt and review attributes; pseudonymized, not guaranteed anonymous, so restrict. To export identities/comments for authorized adjudication, explicitly add `--include-identities` and/or `--include-comments` and use a new private output path. No automatic clinical agreement or approval. Exclude dummy records, document exclusions. For new versions use matching package/exporter; prefer separate version-specific data repository. Do not overwrite prior reference answers.

## 7. Close collection

Set `COLLECTION_ENABLED = "false"` and redeploy; revoke token. Confirm endpoint refuses submissions. Review and adjudicate with qualified clinicians; document disagreements and decisions in restricted records; release only approved non-identifiable aggregates. Follow institutional retention and withdrawal procedures, considering Git history/backups. See `docs/VERIFIED-CASE-CARD.md` for later source-based review. Record version, approval, contributions and evidence in #35/#36 without names/emails/raw responses.

## Files
- `src/survey.mjs`, `docs/questionnaire.json`: versioned questions and sources (same contents).
- `src/page.mjs`: responsive six-page form.
- `src/worker.mjs`: input validation, private repo guard, write, retry handling.
- `wrangler.toml`: disabled-by-default config.
- `scripts/preview.mjs`: read-only local preview.
- `scripts/export_responses.py`: restricted offline JSON-to-CSV and hash validation.
- `tests/worker.test.mjs`: offline server tests.
- `docs/REVIEW-PROTOCOL.md`, `docs/VERIFIED-CASE-CARD.md`, `docs/ADJUDICATION.template.csv`, `docs/INVITATION.md`: review workflow and handoff.

Known limits: no real case summaries yet; clinical wording/references require human confirmation; no external provider deployment, verified identity or institutional approval; shared code not full authentication; no built-in rate limiter; no formal security audit. No patient data or clinical decision use.

---

## Status note — v0.1.1 (2026-12-01)

The custom deployment described in this document is **disabled** (`COLLECTION_ENABLED=false`) and is superseded for the clinical expert consultation by the live Google Form "CardioChrono — Clinical Expert Consultation (v0.1.1)" under Zac's account, per his 2026-12-01 direction and the jointly agreed consultation scope recorded in `docs/REVIEW-PROTOCOL.md` (v0.1.1 addendum). Do not enable collection in this deployment. The questionnaire content itself is frozen at v0.1.1 in `docs/questionnaire.json` and `src/survey.mjs`.
