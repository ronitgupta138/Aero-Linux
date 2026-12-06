"""Swappiness and memory pressure tuning helpers for Aero Linux."""


def recommend_swappiness(ram_gb: float, zram_enabled: bool = True) -> int:
    """Return a recommended vm.swappiness value for the host memory profile."""
    if ram_gb <= 0:
        raise ValueError("ram_gb must be positive")
    if zram_enabled:
        if ram_gb <= 4.0:
            return 150
        if ram_gb <= 16.0:
            return 100
        return 60
    if ram_gb <= 8.0:
        return 30
    return 10


def format_sysctl_conf(swappiness: int, vfs_cache_pressure: int = 50) -> str:
    """Format sysctl configuration lines for kernel memory tuning."""
    if not (0 <= swappiness <= 200):
        raise ValueError("swappiness must be between 0 and 200")
    if not (1 <= vfs_cache_pressure <= 500):
        raise ValueError("vfs_cache_pressure must be between 1 and 500")
    return (
        f"vm.swappiness = {swappiness}\n"
        f"vm.vfs_cache_pressure = {vfs_cache_pressure}\n"
    )
