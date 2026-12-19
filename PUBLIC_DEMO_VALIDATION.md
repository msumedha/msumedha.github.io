# Public GTM portfolio release — 19 December 2026

The approved Portfolio_GTM_Services_Release.zip is unchanged and remains pinned to its SHA-256. Pages extracts it, applies four reviewed HTML overlays, resolves canonical and sharing URLs with the existing preparation script, and deploys on relevant pushes or manual dispatch.

## Public entry points
- /
- /release-intelligence.html
- /signal-intelligence.html
- /gtm-crm-lab.html

Existing workbench, Evidence QA, case studies, Services page, assets and contact links are preserved. Demos run without installation, sign-in or paid APIs. Release Intelligence performs browser-local rule checks and explicitly replays stored factuality predictions only; arbitrary new NLI is not hosted. Signal Intelligence runs browser-side qualification and evidence classification, with conversion predictions gated on reliable outcomes. CRM Handoff Lab simulates the handoff; private developer sandbox tests verified real API creation/replay and live cloud readback with persistent receipts separately. No owner token, service key, CRM identifiers or private verifier location is published. Historical campaign data and reconciliation are private.

## Validation
- Base archive checksum matched existing workflow.
- Site preparation succeeded locally and all relative links resolved.
- JavaScript syntax checks passed.
- 21 mocked DoableClaw interface checks passed.
- StackOptimise mocked interface passed: boot, frozen prediction replay, unmeasured-edit refusal, regression, history redaction and revision approval invalidation.
- Local Chromium executable unavailable; local rendered-browser acceptance could not run.
- Live desktop browser confirmed the homepage links, StackOptimise frozen prediction replay, DoableClaw account search and evidence trace, and simulated CRM approval and identical-ID replay.
- The public simulation is not a production CRM and does not host the local NLI model. Recorded result replay is not live inference.

GitHub Actions handles Pages deployments. See the workflow status for the latest publication.
