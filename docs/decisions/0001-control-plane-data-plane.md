# ADR-0001: Separate control and data planes

Status: Accepted for prototype

## Context
The network must manage identity, scheduling and reliability separately from streaming model tensors and inference results.

## Decision
Maintain a coordinator-focused control plane and a replaceable data plane. Start in a trusted local network; add P2P connectivity after security and fault-tolerance reviews.

## Consequences
This simplifies debugging and allows backends to evolve independently, but the initial implementation is not fully decentralized.
