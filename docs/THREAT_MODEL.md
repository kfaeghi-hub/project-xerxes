# Project Xerxes threat model

## Assets
User prompts and generated text; model weights; host CPU/GPU resources; credentials; model and data artifacts; coordinator availability.

## Adversaries
Compromised volunteer nodes, malicious clients, network attackers, Sybil node operators, malicious weights and compromised dependencies.

## Threats and mitigations
| Threat | Preliminary defense |
|---|---|
| Public worker views prompts/activations | Explicit privacy classification and trusted-node-only routing |
| Malicious model artifact | Immutable revision, hash verification and restricted loading |
| Host compromise via worker | Sandboxed processes, least privilege, no arbitrary RCE |
| DoS/resource abuse | Per-node quotas, admission controls, timeouts, rate limits |
| Forged hardware capability | Treat reports as claims; benchmark and cross-check |
| Wrong model results | Verification and redundant execution research |
| Stolen credentials | Scoped short-lived credentials, rotation and logging hygiene |

## Release gate
Do not launch public volunteer execution before authentication, TLS, quotas, secure artifact loading, incident reporting and the threat model have passed review.
