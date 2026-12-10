# Learning Notes — 11 December 2026

## Project: STUDIO — Preview deployment and Sandbox checkout

### What I accomplished
- Worked from the local project at `C:\Engineering\STUDIO-HANDOVER`.
- Built the Astro website and deployed the preview Worker to Cloudflare using the separate preview configuration:
  `npx wrangler deploy --config .\wrangler.preview.jsonc`.
- Confirmed the public preview URL: https://studio-preview.freddtheai.workers.dev.
- Kept preview resources separate from production resources.
- Confirmed the preview environment uses the `studio-preview` Worker, the `studio-preview-orders` D1 database, the `studio-preview-session` KV namespace, the `studio_orders` and `SESSION` bindings, the `ASSETS` binding, and PayFast Sandbox mode.
- Applied five migrations (0001–0005) to the preview database.
- Confirmed that the preview is hosted on Cloudflare and does not depend on my computer or local development server remaining online.

### GitHub work and release history
- Confirmed PR #7 (storefront, gallery, cart and payment work) was merged.
- Confirmed PR #10 (PayFast hosted-payment signature improvements) was merged.
- Confirmed PR #8 (accessibility, responsiveness and launch-readiness audit) was closed without merging.
- Confirmed PR #9 (duplicate payment retries and pending-order recovery) was closed without merging.
- Verified that `main` matched merge commit `ddd3a86930b1c4581ed333037985f6a9771601de` before the latest preview deployment.
- Redeployed the preview after the merged PR #10 changes were on `main`.

### Checks completed
| Check | Command | Result |
|---|---|---|
| Automated tests | `npm test` | 20 passed, 0 failed |
| Production dependency audit | `npm audit --omit=dev` | 0 vulnerabilities reported |
| Astro build | `npm run build` | Completed successfully |

- The build emitted an SVG optimisation warning about deprecated attributes referenced by a selector. It did not stop the build.

### PayFast Sandbox checkout
- Checked that the Sandbox merchant ID and merchant key belonged to the same Sandbox account.
- Had the account owner confirm the Sandbox passphrase.
- Configured the Worker secrets `PAYFAST_MERCHANT_ID`, `PAYFAST_MERCHANT_KEY` and `PAYFAST_PASSPHRASE` without exposing their values.
- Worked through the hosted-payment signature implementation and documented field ordering.
- Completed a Sandbox checkout and reached the confirmation screen.
- The confirmation showed that the pre-order was paid and awaiting print preparation.

### What this test does and does not prove
- The successful checkout confirms that the hosted Sandbox checkout flow reached the website's confirmation screen.
- I have not yet independently verified that PayFast's ITN notification was validated and that the corresponding order record was updated correctly in the preview D1 database.
- This is evidence of a successful Sandbox checkout experience, not proof that the complete payment-notification lifecycle is verified.
- No production deployment, production migration or live payment activation was performed.

### Remaining work before production
1. Verify PayFast ITN signature validation and notification handling.
2. Confirm that a validated payment updates the correct order in preview D1.
3. Complete manual accessibility checks, including keyboard and screen-reader behaviour.
4. Test mobile, tablet and desktop layouts.
5. Review gallery image alt text.
6. Configure the contact form with an owner-approved destination.
7. Review the payment recovery safeguards; PR #9 was closed and its changes are not in `main`.
8. Obtain explicit production approval and verify live PayFast credentials and ITN configuration before any live launch.

## Technical lessons
- Use separate Cloudflare configurations and resources for preview and production.
- A successful build, automated test suite and dependency audit provide useful evidence, but they do not replace manual checks or end-to-end payment-notification verification.
- Reaching a payment confirmation page is not sufficient evidence that the payment provider's ITN was validated and persisted to the database.
- A Cloudflare Worker deployment runs on Cloudflare infrastructure; the local computer and development server can be switched off without taking the deployed preview offline, provided the Cloudflare account and Worker remain active.

## Evidence
- Preview website: https://studio-preview.freddtheai.workers.dev
- Repository: https://github.com/ST10535741-Bonginkosi-Masango/studio
- Engineering learning-notes repository: https://github.com/ST10535741-Bonginkosi-Masango/Engineering

