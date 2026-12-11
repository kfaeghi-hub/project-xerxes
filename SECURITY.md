# Security policy

**Status:** pre-1.0 experimental research software. No public, untrusted network is supported.

## Responsible disclosure
Please do not publish exploit details in a public issue. Use GitHub's private vulnerability reporting for this repository if enabled, or the published private maintainer security contact once configured. Include impact, affected version, prerequisites, reproduction and mitigations, without exposing real user data.

## Default restrictions
- Use only trusted machines and networks in early prototypes.
- Do not run arbitrary untrusted code on volunteer hosts.
- Do not submit sensitive prompts to public/untrusted inference workers.
- Keep APIs bound to localhost unless authentication, authorization and transport security are configured.
- Restrict filesystem, container, process and network permissions.
- Never log secrets, bearer tokens, personal data or full private prompts.
- Treat peer capability reports, outputs and model artifacts as untrusted.
- Validate model provenance, licenses, digests and loading formats.

Transport encryption does **not** hide plaintext prompts or activations from a node that computes on them. Confidential inference needs a separately reviewed architecture.

## Handling
Maintainers privately assess reports, coordinate fixes and advisories, and disclose after reasonable mitigation. Security support initially targets the default branch. See docs/THREAT_MODEL.md.