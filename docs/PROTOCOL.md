# Protocol draft v0

This is a **design draft**, not a stable public API.

## Node registration
Proposed properties: node ID, agent/protocol version, time-stamped hardware report, supported execution backends, local resource limits, operator consent and current availability. Do not put secrets in public capability reports.

## Device inventory
Report each device's compute backend, driver/runtime versions, memory capacity and currently allocatable bytes. Host RAM, VRAM and storage must be distinguished. Network RTT and throughput estimates need measurement time and peer identifiers.

## Workload state machine
`queued -> planned -> assigned -> running -> completed`; terminal alternatives `failed`, `cancelled`, `expired`.

## Worker leases
Every assignment has a bounded lifetime, renewable under authenticated heartbeats; stale assignments must expire.

## Model manifest
Immutable model revision, tokenizer, architecture, quantization, artifact checksums, memory estimates, supported backends, license and redistribution policy.

## Compatibility
Version all interoperable messages and reject unsupported protocol-major versions explicitly.
