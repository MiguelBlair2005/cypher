# Publishing the one-page offer

A local file cannot be linked from an outreach reply. It needs a public URL. The hosting provider was a user decision: GitHub Pages, chosen on 28 November 2026.

The `Deploy offer to Pages` workflow publishes the `offer/` directory on every push to `integration/security-questionnaire`.

Live URL: https://miguelblair2005.github.io/cypher/

The offer was withdrawn on 28 November 2026. The page is kept for reference only; see the ADR in `docs/adr/`.

The `github-pages` environment allows branches matching `integration/*`. If the deployment target changes, update that branch policy and the workflow trigger together.
