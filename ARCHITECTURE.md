# Architecture

## Mission
Build a hardware-agnostic decentralized AI infrastructure that can assemble heterogeneous resources into a shared model-serving and AI-workload network. The initial target is feasibility, reliability and measurement—not a claim of performance superiority.

## Separation of concerns

```text
        Client / SDK / API
                 |
       +---------v-----------+
       |    Control plane    |
       | identity & policy   |
       | registry & leases   |
       | scheduling & plans  |
       +---------+-----------+
                 | assignments
     +-----------+-------------+
     |           |             |
 +---v----+  +---v----+   +----v---+
 | Node A |  | Node B |   | Node C |
 | agent  |  | agent  |   | agent  |
 | engine |  | engine |   | engine |
 +--------+  +--------+   +--------+
       data plane: backend-specific streams
```

The coordinator initially runs in a single trusted local environment. Later protocol-compatible implementations may use P2P discovery, encrypted direct transports, relays and regional scheduling.

## Core modules
- **Node agent:** hardware inventory, consent/availability, heartbeats, local resource limits, backend lifecycle.
- **Model registry:** immutable revisions, manifests, quantizations, model license metadata and verified artifacts.
- **Coordinator:** identity, discovery, workload states, leases, cancellation and policy.
- **Scheduler:** hard eligibility filters, topology-aware placement, latency and throughput predictions.
- **Execution adapters:** backend-agnostic interface for local execution, replicated serving, pipeline partitioning and task parallelism.
- **Network:** data-plane transport with backpressure, telemetry, versioning and recovery.
- **Observability:** structured logs, throughput, TTFT, tail latency, bytes transferred and failure metrics.

## Execution modes
1. Replica serving: whole-model replicas handle independent requests.
2. Pipeline parallelism: successive layer partitions run on distinct machines.
3. Task parallelism: independent steps use independent models or workers.
4. Future: MoE expert placement and prefill/decode disaggregation.

Cross-internet tensor parallelism is not the default: repeated small synchronization messages can overwhelm consumer links. Combining remote system RAM does not produce coherent VRAM; memory and transfer bandwidth remain local constraints.

## Scheduler
First reject nodes that fail required model/backend compatibility, allocatable memory, security policy or health. Rank valid execution **plans** based on compute, network transfer, queue time, energy and expected retry cost. Independently selecting the fastest node for every stage is insufficient.

## Proposed adaptive network-aware execution (RFC review pending)

[RFC 0002: Adaptive network-aware execution and workload decomposition](rfcs/0002-adaptive-network-aware-execution.md) extends the existing scheduler with measured path discovery, workload-specific candidate decomposition, mixed-tier execution plans, and safe fallback from local/cluster/LAN to regional, global and intermittent networks. Network tiers are discovery heuristics, not fixed speed thresholds; whole-plan suitability determines placement. Keep privacy, compatibility, correctness and resource limits as hard constraints. If no legal plan exists, queue or fail explicitly rather than relaxing policy. The initial customer workload is trusted AI-assisted software development (isolated build/test/review DAGs); the physical distributed inference milestone remains intact. Implementation and adoption are pending RFC review.

## Security boundary
Public workers are untrusted. TLS secures traffic but does not conceal work from the worker performing it. Confidential prompts must be restricted to trusted workers until stronger measures are demonstrated. Do not support arbitrary remote execution in the public alpha.

## Protocol
Public protocol schemas must be explicitly versioned with backwards compatibility rules. Read docs/PROTOCOL.md and rfcs/README.md.

## Definition of first distributed-inference success
One client request uses **two physical GPU hosts** for one model, completes generation, reports model version/placement, and produces reproducible latency, throughput and network metrics against a single-host baseline. Simulated nodes do not satisfy this milestone.