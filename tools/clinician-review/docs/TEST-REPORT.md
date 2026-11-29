# Development validation

- Node.js 22: 9/9 offline server and questionnaire consistency tests passed. GitHub requests were mocked, including privacy guard, valid submissions, retry idempotency, and failure handling.
- Python 3: export integration passed using a worker-generated mock JSON record. Verified default name/email/comment exclusion, 20 long rows, optional identified export, and spreadsheet formula escaping.
- Embedded JavaScript passed Node syntax check.
- Attempted Chromium browser automation on localhost and a mocked URL; both navigations were blocked by the execution environment. Full browser interaction, accessibility and live deployment remain unverified. Zac must test mobile/desktop navigation and dummy submission before inviting reviewers.
- `preview.html` is an offline no-write version for inspection, not the deployable endpoint.
- No live GitHub or Cloudflare write, clinician data, or credentials were used in tests. Institutional and clinical approval pending.
