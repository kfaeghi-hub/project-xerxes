# RFC 0002 — Adaptive network-aware execution and workload decomposition

- Status: Founder-endorsed direction; draft for community review
- Date: 2026-12-24
- Authors: Project Xerxes steward (design direction), AI-assisted drafting
- Related issue: [#20](https://github.com/kfaeghi-hub/project-xerxes/issues/20); builds on [#8](https://github.com/kfaeghi-hub/project-xerxes/issues/8) and [#9](https://github.com/kfaeghi-hub/project-xerxes/issues/9)
- Target milestones: M1–M7, staged below
- Related: [ADR-0001](../docs/decisions/0001-control-plane-data-plane.md), [C++20 native core proposal (PR #19)](https://github.com/kfaeghi-hub/project-xerxes/pull/19)

## Summary

**Use the fastest suitable resources available. When they are insufficient, unavailable, or inefficient, adapt the execution strategy, decompose the workload where its semantics permit, and distribute work across progressively broader networks while preserving correctness, security, reliability and efficiency.**

Xerxes should discover available network paths and hardware, estimate end-to-end costs, and choose both *where* work runs and *how* it is partitioned. Network fallback is a planning capability, not simply forwarding packets or assigning the entire job to the next node. The scheduler must also consider a cheaper or faster broad-network plan even when local links are available. A mixed-tier plan may be optimal.

## Motivation

Harvesting heterogeneous spare computing power requires more than GPU aggregation. A fast device attached through a slow link may be inferior to a slower device with cached data. WAN synchronization overhead may make model-layer or tensor partitioning untenable, while independent software builds, tests, agent tasks and batch jobs can tolerate high latency. Unstable nodes may contribute useful, checkpointable work.

The project's first customer/use case is the steward's AI-assisted software development factory: distribute isolated builds, tests, static analysis, coding and independent review tasks. Start with deterministic, bounded operations before agent-generated or arbitrary code. Preserve the existing two-physical-GPU-host distributed inference proof as a separate research milestone rather than silently replacing it.

## Goals and non-goals

- Discover resources, connectivity, shared bottlenecks, capabilities and changes at runtime; avoid fixed bandwidth or geography assumptions.
- Choose a feasible execution plan across devices, links and strategy adapters, with explainable costs and rejection reasons.
- Adapt granularity, partitioning, concurrency, checkpoint policy and placement to the workload and network.
- Support local, trusted LAN and later permissioned regional/WAN/P2P participation, including intermittently available nodes where appropriate.
- Measure rather than claim performance improvement; publish negative results and compare against single-host baselines.
- Preserve Apache-2.0, monorepo, hardware neutrality, worker consent, separate control/data planes, and protocol compatibility.
- Non-goals: coherent VRAM across arbitrary nodes, guaranteed speedups, universal program decomposition, arbitrary untrusted remote shell execution, invented performance thresholds, or an immediate permissionless public network. Novelty is a research hypothesis, not an assertion of first invention.

## Proposed design

### 1. Dynamic network tiers (candidate discovery, not mandatory priority)

| Tier | Connectivity | Representative suitable work |
|---|---|---|
| T0 | Same device/host; RAM, GPU interconnect, PCIe | Local inference, tightly coupled operations |
| T1 | Fast cluster fabric, direct GPU links, high-speed Ethernet | Tensor and sequence parallelism, collectives, training, tightly coupled pipelines if benchmarked |
| T2 | Measured wired or wireless LAN | Builds, tests, local model pipelines, independent inference and agents |
| T3 | Regional or other stable higher-latency WAN | Independent requests, task DAG stages, coarse data processing |
| T4 | Global routed/P2P network with variable latency and bandwidth | Independent coding/review tasks, batch inference, rendering, checkpointed work |
| T5 | Intermittent or highly constrained connectivity | Delay-tolerant, resumable, verified asynchronous jobs |

These are logical profiles, not hard-coded speeds or geography requirements. Detect transport and path capabilities separately from physical network topology (point-to-point, star, mesh, hierarchical or relay). NVLink is an accelerator interconnect, not a general WAN transport. A wireless link can outperform a wired bottleneck; a distant node with a cached input can outperform a nearby node. Track actual directional end-to-end application goodput and RTT. Lower-tier candidates are considered only when policy and deadline permit; otherwise queue, execute locally, or return an explicit no-feasible-plan reason. Never fall back through security boundaries.

### 2. Capability and topology discovery

The authenticated registry stores timestamped, expiring claims and measured evidence:
- Node identity, operator consent, trust/tenant, supported protocols, OS/architecture, CPU, GPU/backend/driver, allocatable RAM/VRAM/storage, quotas and available concurrency.
- Model/runtime/version compatibility, immutable artifact digests, cached data, accelerator locality and device interconnect capability.
- Directional link measurements: peer/path identity, application goodput, RTT and jitter, loss, failure/availability history, relay/NAT constraints, sample age/confidence; infer shared uplink contention from bounded tests where possible.
- Queue estimates, workload-specific compute benchmarks, availability window, thermal/energy constraints and estimated resource/credit cost (when supported).

Use bounded opt-in active probes and passive transfer telemetry; do not scan unrelated networks. Price stale or uncertain measurements conservatively. Do not infer authorization from the presence of an interface; authenticate nodes and enforce policy independently. Use a sparse resource graph initially rather than an all-pairs probe storm.

### 3. Workload and adapter contract

Represent supported workloads as a versioned dependency graph with stable job/task IDs, immutable input hashes, declared outputs, resource and compatibility requirements, privacy class, permissions, deadlines, priority, allowed execution modes, partition constraints, estimated communication size/frequency, cost limits, retry/idempotency semantics, checkpoint format and verification rule. A graph edge declares data dependency and transfer cost; tasks can run concurrently only when dependencies permit. Unsupported or side-effectful work remains indivisible unless explicitly safe.

Adapters expose capability discovery, plan enumeration, feasibility checks, estimates, resource reservation, run/cancel, telemetry, checkpoint/restore (optional) and result verification. An adapter must advertise supported semantics; there is no automatic arbitrary-program splitting. Start with task graphs and independent request adapters; add backend-specific partitioned-model adapters later. Keep API types independent of Python or C++ implementation choices; preserve compatibility with the pending C++20 direction.

| Strategy | Typical communication pattern / feasibility caveat |
|---|---|
| Local / replica serving | Independent requests, data/model transfer and caching |
| Task / agent parallelism | Coarse dependencies; isolated build/test/review tasks, worktree/change integration |
| Data parallelism | Independent batches or gradient synchronization; training collectives may be expensive |
| Pipeline parallelism | Ordered stage transfers; memory, bubbles and activation traffic |
| Tensor parallelism | Frequent collectives; high goodput, low latency and backend support usually required |
| Expert parallelism | Routing/all-to-all traffic and imbalance; model-specific |
| Sequence / context parallelism | Context and synchronization traffic; model/backend-specific |
| Distributed training | State, optimizer and gradient synchronization; correctness and convergence gates |
| Federated learning | Local updates and aggregation; privacy leakage and poisoning remain risks |
| Speculative inference | Draft/verifier compatibility, acceptance rate and transfer overhead |
| Prefill/decode or hybrid strategies | State handoff, KV cache size, compatibility and combined costs |

Each strategy is a research candidate, not an implemented guarantee. Evaluate heterogeneous nodes and LAN/WAN suitability separately across workloads.

### 4. Adaptive planner and scoring

1. Register workload and identify legal decomposition alternatives, preserving outputs, numerical tolerances and dependencies.
2. Construct a resource/link snapshot; reject candidates on privacy/trust, consent, isolation, backend compatibility, memory, licenses, quotas, health, deadline and unsupported semantics.
3. Enumerate bounded candidate plans: local, clustered, LAN, regional, WAN, intermittent and combinations. Generate safe coarser-grained alternatives if fine-grained synchronization is unsuitable. Include queue/reject options and single-node baselines.
4. Estimate makespan along the dependency graph's critical path, including compute, queue, artifact/cache staging, transfer (bytes / usable goodput + protocol RTT rounds), synchronization, contention, checkpoint/restart, verification, aggregation and tail/failure risk. Account for overlapping transfers only when measured or modeled explicitly.
5. Rank feasible plans using a normalized, configurable objective: expected completion time + weighted tail-risk, energy/credits and network usage. Hard limits and correctness are never traded away. Record estimate versions, units, confidence, decision reason and rejected alternatives.
6. Reserve resources with leases, dispatch idempotent attempts, verify outputs and commit results atomically; settle credits only for verified useful work with deduplication.
7. Replan on node loss, material link change, workload change, stale telemetry or better available placement. Replan pending tasks first. Move running tasks only at supported safe boundaries, when expected improvement exceeds migration/restart cost; enforce hysteresis, minimum dwell, retry and probe budgets. Do not change numerical behavior or model identity silently.

Example: attempted tensor parallelism on a congested link fails feasibility. Try a supported pipeline or single-host model; if the workload contains independent requests, replicate or divide those across suitable peers. If the original model cannot fit and has no supported equivalent partition, return infeasible rather than silently substitute a smaller model. For a software DAG, keep proprietary input on trusted machines, offload independently authorized build/test shards, and let slower nodes process checkpointable, non-sensitive independent tasks.

### 5. Logical subsystem responsibilities

- Node/runtime: resource discovery, workload execution, consent, quotas, local isolation and telemetry.
- Network layer: peer connectivity, bounded discovery/probing, path metrics, secure transports, backpressure.
- Control plane: registry, workload analyzer/decomposition planner, adaptive scheduler, leases, cancellation and policy.
- Data plane/adapters: artifact transfer/cache, backend-specific streams, partition mechanics and checkpointing.
- Reliability and verification: attempt IDs, fencing tokens, immutable output digests, deterministic tests or workload-specific verification, recovery and audit.
- Accounting: usage, verified result receipts, deduplicated compute-credit ledger; rewards are internal accounting research, not a token offering.
- Benchmark/observability: decision traces, reproducible profiles, metrics, drift and uncertainty. These are responsibilities, not a requirement to create separate services.

### 6. Recovery and credit semantics

Use bounded leases and monotonically increasing assignment generations; reject stale results after expiry/reassignment. Retry only retry-safe or checkpointable work. Reconnect intermittent workers through authenticated channels and reconcile attempts, checkpoints and artifact hashes. A failed or cancelled graph must expose its terminal state, clean temporary artifacts according to retention policy, and not report success. Treat side effects separately: at-least-once execution does not imply exactly-once external effects. Only one accepted result per logical task may trigger one settlement, with verifier receipts and auditable accounting; duplicate execution or unverifiable work must not double-pay. A suspicious result may trigger independent confirmation under policy and budget.

## Alternatives

- Local-only scheduling: simpler and predictable, but discards useful capacity; retain as baseline and fallback.
- Fixed tier cascade: intuitive, but ignores congestion, cache locality, queues and compute; instead use feasibility and whole-plan scoring with broadening candidate search.
- One distributed architecture everywhere: easy to prototype, poor fit across workloads and networks; use interchangeable adapters.
- Split every model over WAN: high communication overhead and failure exposure; only consider experimentally if correctness and benchmark results warrant.
- Full peer-to-peer orchestration from day one: avoid premature complexity; begin with the trusted coordinator under ADR-0001 and evolve protocol-compatible decentralized discovery later.

## Compatibility and migration

Extend the existing registry, lease and scheduler designs incrementally. Add optional versioned measurement and workload descriptors before making them required; stale or absent data must never bypass mandatory eligibility. Preserve existing model manifest and single-host baseline. No wire-format changes in this documentation PR; schema migration, capability negotiation and adapter interface versions require reviewed implementation RFCs. The pending C++20 native core proposal is complementary, not superseded.

## Security and privacy

- Public workers are untrusted; encryption in transit does not hide prompts, source, activations or model data from workers. Private source, credentials, secrets or confidential inputs must stay on explicitly authorized trusted nodes. Do not permit arbitrary remote execution on public volunteers.
- Before any remote build/test worker: authenticated enrollment, explicit job allowlist, disposable isolated execution, least privilege, scoped credentials, bounded egress, CPU/RAM/disk/time quotas, artifact provenance and failure tests. Never forward repository secrets as default inputs.
- Validate claims with bounded probes and cross-checks, protect against forged metrics, Sybil manipulation, malicious relay, replay, data leakage and result poisoning. No trust promotion due solely to fast links.
- Data residency, licensing and tenant constraints apply to intermediate outputs, checkpoints, caches and retries. Keep logs free of secrets; expose aggregate network telemetry and consent-controlled node identifiers.
- Public/community execution remains gated by existing threat model and independent security review.

## Validation, tests and benchmarks

Start with a simulator and trusted two-host development network; use permitted network shaping to test profiles and compare real physical-host results separately. Measure actual link characteristics; illustrative shaping profiles (not pass thresholds) include 1 Gbps / 1 ms, 100 Mbps / 5 ms, 25 Mbps / 50 ms, 5 Mbps / 150 ms, and intermittent disconnects with loss/jitter. Record measured goodput and actual RTT rather than assuming configured values.

| Gate | Evidence |
|---|---|
| Discovery | Multiple eligible paths; expired/forged/unavailable metrics handled; directionality and cache locality reflected |
| Placement | Fixed workload and snapshot produce deterministic decision and reasons; slow nearby vs fast distant counterexample; no feasible plan returned when mandatory constraints fail |
| Decomposition | Independent tasks use multiple nodes when predicted beneficial; dependency order and output digests match local baseline; indivisible work never split unsafely |
| Fallback | Link deterioration or loss leads to safe alternative, retry or explicit failure; policy never relaxed; test unavailable intermediate tiers and mixed tiers |
| Recovery | Node disconnect, duplicate results, stale lease, cancellation and corrupted artifact; verified result once, credit at most once, bounded retry/migration |
| First customer | Real trusted coding-factory build/test/review graph with verified output, elapsed time and coordination overhead compared with local execution |
| Inference | Existing two-physical-GPU-host M3 proof; matching model revision, quantization, context, sampling/tolerance and baseline; report TTFT, token throughput, p95 latency, GPU/CPU memory and transferred bytes |

Record job makespan, useful throughput, tail latency, transfer overhead, retries, verification cost, planner overhead, cache hit rate, peak memory, optional energy and credits, failure rate and reproducibility. For model experiments also record hardware/drivers, backend revision, model manifest, batch size, context and output correctness. Compare local-only, fastest-worker, fixed-tier and adaptive strategies; report regressions. Use repeated runs and held-out workload/network profiles; set numeric performance gates only after baseline measurements, without waiving functional/security gates.

## Rollout and rollback

1. M1: authenticated local node registration and timestamped capability/measurement inventory; simulator, bounded discovery and expiry.
2. M2: policy-first whole-plan scoring, deterministic DAG decomposition, local/LAN adapters, decision traces and shaped-network tests. First trusted build/test graph after isolation controls are ready; compare local baseline.
3. M3: existing two-physical-GPU-host inference proof and adapter feasibility comparisons. No requirement to force tensor or pipeline execution onto unsuitable hardware.
4. M4: leases/fencing, artifacts, isolation, checkpoint/retry, cancellation, failure injection and result deduplication; only then extend trusted workload automation.
5. M5: benchmark additional backend and parallelism candidates across CPU, NVIDIA, AMD, Intel and mixed hardware where practical.
6. M6: security-reviewed permissioned regional/WAN/P2P pilots, intermittent workers and verification/accounting; opt-in only, non-sensitive supported jobs.
7. M7: reciprocal verified-compute-credit economy, user API and community service after economics and security review.

Feature flag new policies/adapters; default to local/trusted execution. Emergency disable remote dispatch, drain leases, revoke credentials and roll back to prior planner; preserve accepted results and audit/ledger integrity. No runtime implementations or tests are delivered by this RFC.

## Open questions

- Which first coding tasks, artifact types and verification rules provide measurable value without arbitrary execution?
- Which probe budget, measurement expiry and replan threshold work for real LAN/WAN profiles?
- Which adapter strategies and transport implementations win under reproducible benchmarks?
- Which checkpoint formats are portable across backends, and how are score weights chosen?
- How should contribution reputation, credits, disputed results and privacy policy be governed?

## Decision

Founder-endorsed direction, proposed for formal adoption. Follow the seven-calendar-day RFC discussion and maintainer process in [GOVERNANCE.md](../GOVERNANCE.md). This proposal does not authorize public execution, claim novelty, or modify the accepted security boundaries.
