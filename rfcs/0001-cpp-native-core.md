# RFC 0001 — C++20 native core

Status: Founder-approved direction; community review and implementation pending.
Date: 2026-12-13

## Decision
C++20 is the primary language for native execution, node agents, scheduling, memory management and performance-critical networking. Rust is not required. Retain existing Python prototype, SDK and benchmark harness; migrate incrementally. Preserve Apache-2.0, community governance and monorepo.

## Stack
- CMake, GoogleTest, Google Benchmark, GitHub Actions; Windows and Linux first.
- llama.cpp/GGML and GGUF as first interchangeable inference backend; pin tested upstream revisions.
- CUDA first; evaluate Vulkan, HIP/ROCm, SYCL/oneAPI and CPU backends separately. macOS and Android are future targets.
- llama.cpp RPC for trusted LAN experiments only; never expose directly to public networks.
- Evaluate Boost.Asio and gRPC for custom transport/control interfaces; established TLS libraries, no custom cryptography.
- Python SDK, research and benchmarks; TypeScript future dashboard; SQL persistent metadata when needed.

## Architecture
Separate control plane, backend-specific data plane and hardware abstraction. Version execution adapter interfaces for inventory, model loading, placement, execution, cancellation and telemetry. Preserve replica, pipeline and task parallelism. Develop topology-aware scheduling, adaptive partitioning, discovery, failure recovery and network-aware optimization where benchmarks justify it. Remote memory is not coherent VRAM.

## Prototype
1. Establish reproducible single-host GPU and GPU+CPU baselines.
2. Inventory two physical hosts; use CPU worker if supported, otherwise a second GPU host.
3. Execute one model across hosts with verified placement; compare identical model revision, quantization, context and workload.
4. Measure TTFT, tokens/s, tail latency, network bytes, peak RAM/VRAM, errors and correctness over Ethernet and optionally Wi-Fi.
5. Demonstrate cancellation, bounded resources and safe failure handling.
6. Publish reproducible results including regressions. CPU-only secondary host is exploratory, not a replacement for the existing two-GPU-host acceptance criterion without separate approval.

## Safety and quality
RAII, smart pointers, bounded buffers, input validation, strict warnings, static analysis, ASan/UBSan, supported race detection, fuzz protocol parsers, dependency/license review and CI. Authenticate nodes and encrypt custom transport before untrusted-network deployment. TLS does not hide prompts from executing workers. No arbitrary remote execution. Keep RPC isolated on trusted LAN.

## Migration
Add native CMake targets and adapter contracts alongside Python sources; update architecture, roadmap, contributor setup and CI in reviewed implementation changes. Do not claim backend compatibility or performance until tested.

## Open questions
Secondary host capabilities, backend build compatibility, transport selection, measurable acceptance thresholds after baseline. Commercial licensing boundaries are outside this RFC.
