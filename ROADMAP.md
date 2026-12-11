# Project Xerxes development roadmap

Milestones are based on verified exit conditions, not release-date promises.

## M0 — Public foundation
- [x] Name Project Xerxes, choose Apache-2.0, community governance and monorepo.
- [x] Publish architecture, policies, templates and initial issue backlog.
- [ ] Enable Discussions, protected branches, private vulnerability reporting, maintainer contact and CI.
- [ ] Recruit initial reviewers and cross-hardware testers.

**Exit:** a public repository with validated contribution workflows.

## M1 — Local node and coordinator
- [ ] Node registration, identity, heartbeat and expiry.
- [ ] CPU/RAM and optional GPU capacity reports.
- [ ] Persistent node registry, local simulation harness.
- [ ] Hardware-independent unit tests.

**Exit:** two local agents register and appear in the coordinator.

## M2 — Scheduler and baselines
- [ ] Hard eligibility constraints and explicit rejection reasons.
- [ ] Topology-aware resource placement and workload leases.
- [ ] Benchmark suite comparing single-host and candidate execution plans.

**Exit:** deterministic scheduling decisions and repeatable benchmark reports.

## M3 — Distributed inference proof
- [ ] Select a model and compatible partitioned inference backend.
- [ ] Two machines actually execute model partitions over a LAN.
- [ ] Stream generation and collect latency/throughput/transfer metrics.

**Exit:** verified two-physical-machine inference with recorded baseline.

## M4 — Reliability and security
- [ ] Failure injection and lease-based recovery.
- [ ] Worker authentication and encrypted transport.
- [ ] Resource quotas, model artifact verification, process isolation.
- [ ] Security review of protocol and data flow.

**Exit:** documented controlled behavior during node failure and abuse attempts.

## M5 — Multi-engine, multi-hardware
- [ ] Stable inference backend abstraction.
- [ ] NVIDIA, AMD, Intel and CPU paths where practical.
- [ ] Compatibility matrix, model manifests, quantization experiments.

**Exit:** multiple execution backends conform to shared tests.

## M6 — Community network alpha
- [ ] Peer discovery, NAT handling, relays and regional topology awareness.
- [ ] Explicit volunteer opt-in, node policy, abuse controls.
- [ ] Integrity and reputation signals.

**Exit:** permissioned volunteer deployments demonstrably safe for *non-sensitive* workloads.

## M7 — Mosaic-compatible open AI cloud concept under the Xerxes brand
- [ ] API/SDK and user portal.
- [ ] Fair usage accounting and optional sponsored compute pools.
- [ ] Transparent economics, maintenance and neutrality policy.
- [ ] Evaluate foundation governance.

**Exit:** usable community-facing service, separately security reviewed.

## Research backlog
Efficient offloading, quantization, compression, heterogeneous parallelism, secure/verifiable inference, federated training and multimodal workloads. These are ideas to investigate, not features already working.