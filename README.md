# Project Xerxes

**Open, community-built infrastructure for decentralized AI compute.**

Project Xerxes is an Apache-2.0 open-source project for research and engineering of a heterogeneous distributed AI network. Its goal is to make open-weight models accessible by coordinating computers contributed by volunteers, while making performance, security and reliability measurable.

> One network. Many computers. Shared AI infrastructure.

## Status

**Foundation / experimental prototype.** The project is not production-ready. Initial work prioritizes a coordinator, hardware inventory, simulator, scheduling and reproducible LAN inference experiments. Never submit confidential prompts to untrusted workers.

## Mission

- Enable diverse GPUs, CPUs and machines to join a shared AI infrastructure.
- Support interchangeable local and distributed inference backends.
- Optimize work placement by capability, topology, latency, bandwidth and reliability.
- Keep the network protocol, reference implementation and community development open.
- Make contributions possible without specialized hardware.

## Proposed adaptive network-aware direction

[RFC 0002: Adaptive network-aware execution and workload decomposition](rfcs/0002-adaptive-network-aware-execution.md) describes how Xerxes could automatically discover connectivity, choose suitable nodes and execution strategies, and split eligible work across progressively broader or slower networks when necessary. The first customer workload is trusted AI-assisted software development; distributed model inference remains a core research track. This direction is proposed for review, not implemented functionality.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md), [GOVERNANCE.md](GOVERNANCE.md), [SECURITY.md](SECURITY.md), [ARCHITECTURE.md](ARCHITECTURE.md) and [ROADMAP.md](ROADMAP.md). Contributions to documentation, testing, hardware compatibility, performance and code are welcome.

## Getting started

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev]'
uvicorn xerxes.coordinator.app:app --reload
```

For Windows PowerShell, activate the environment using `.venv\Scripts\Activate.ps1`.

The initial service exposes only development health/version endpoints, not a functioning distributed inference engine.

## Licensing

Source code is licensed under the [Apache License, Version 2.0](LICENSE). Model weights, datasets and third-party dependencies carry separate licenses. Project trademarks are not granted under Apache-2.0.

## Roadmap

See [ROADMAP.md](ROADMAP.md). The first technical milestone is two local machines registering with one coordinator, followed by reproducible two-machine model execution.
