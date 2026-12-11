from xerxes.node.hardware import collect_host_capabilities


def test_host_capabilities_has_units_and_cpu() -> None:
    result = collect_host_capabilities()
    assert isinstance(result["cpu_logical_threads"], int)
    assert result["cpu_logical_threads"] >= 1
    assert result["memory_total_bytes"] > 0
    assert result["memory_available_bytes"] > 0
    assert result["gpu_devices"] == []
