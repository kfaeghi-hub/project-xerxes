from __future__ import annotations

import platform
from typing import Any

import psutil


def collect_host_capabilities() -> dict[str, Any]:
    """Collect basic host facts; GPU detection is a future optional adapter."""
    memory = psutil.virtual_memory()
    return {
        "platform": platform.platform(),
        "machine": platform.machine(),
        "processor": platform.processor(),
        "cpu_logical_threads": psutil.cpu_count(logical=True) or 0,
        "memory_total_bytes": memory.total,
        "memory_available_bytes": memory.available,
        "gpu_devices": [],
        "gpu_discovery_status": "not_implemented",
    }
