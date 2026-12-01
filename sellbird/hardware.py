"""Local hardware detection and Ollama model recommendations."""

from __future__ import annotations

import os
import platform
import shutil
import subprocess


def _mac_memory_gb() -> float | None:
    try:
        result = subprocess.run(
            ["sysctl", "-n", "hw.memsize"],
            capture_output=True,
            text=True,
            timeout=3,
            check=True,
        )
        return round(int(result.stdout.strip()) / (1024 ** 3), 1)
    except (OSError, ValueError, subprocess.SubprocessError):
        return None


def _linux_memory_gb() -> float | None:
    try:
        with open("/proc/meminfo", encoding="utf-8") as file:
            for line in file:
                if line.startswith("MemTotal:"):
                    return round(int(line.split()[1]) / (1024 ** 2), 1)
    except (OSError, ValueError):
        pass
    return None


def _windows_memory_gb() -> float | None:
    try:
        result = subprocess.run(
            ["wmic", "computersystem", "get", "TotalPhysicalMemory", "/value"],
            capture_output=True,
            text=True,
            timeout=5,
        )
        for line in result.stdout.splitlines():
            if line.startswith("TotalPhysicalMemory="):
                return round(int(line.split("=")[1]) / (1024 ** 3), 1)
    except (OSError, ValueError, subprocess.SubprocessError):
        pass
    return None


def detect_hardware() -> dict:
    """Detect basic hardware without sending system information anywhere."""
    system = platform.system()
    memory = (
        _mac_memory_gb() if system == "Darwin"
        else _linux_memory_gb() if system == "Linux"
        else _windows_memory_gb() if system == "Windows"
        else None
    )

    gpu = "Not detected"
    if system == "Darwin" and platform.machine() in {"arm64", "aarch64"}:
        gpu = "Apple Silicon integrated GPU (shared unified memory)"
    elif shutil.which("nvidia-smi"):
        try:
            result = subprocess.run(
                ["nvidia-smi", "--query-gpu=name", "--format=csv,noheader"],
                capture_output=True,
                text=True,
                timeout=5,
                check=True,
            )
            gpu = result.stdout.strip() or "NVIDIA GPU detected"
        except (OSError, subprocess.SubprocessError):
            gpu = "NVIDIA GPU utility found; details unavailable"

    return {
        "system": system,
        "machine": platform.machine(),
        "processor": platform.processor() or platform.machine(),
        "logical_cpu_cores": os.cpu_count(),
        "ram_gb": memory,
        "gpu": gpu,
    }


def recommend_models(ram_gb: float | None) -> list[dict]:
    """Return practical approximate model-size recommendations."""
    if ram_gb is None:
        return [{"model_size": "4B quantized", "recommendation": "Conservative starting point; check available memory."}]

    if ram_gb < 8:
        return [{"model_size": "1B–3B quantized", "recommendation": "Use a small quantized model; performance may be limited."}]
    if ram_gb < 16:
        return [{"model_size": "4B quantized", "recommendation": "Good starting point for a laptop."}]
    if ram_gb < 32:
        return [
            {"model_size": "4B quantized", "recommendation": "Faster responses and lower memory use."},
            {"model_size": "7B–8B quantized", "recommendation": "Possible depending on context length and other running applications."},
        ]
    if ram_gb < 64:
        return [
            {"model_size": "8B quantized", "recommendation": "Practical general-purpose option."},
            {"model_size": "14B quantized", "recommendation": "May work with memory-conscious settings."},
        ]
    return [
        {"model_size": "14B quantized", "recommendation": "Good starting point for higher-capacity local inference."},
        {"model_size": "30B–32B quantized", "recommendation": "Possible depending on quantization, context length, and available memory."},
    ]


def hardware_report() -> dict:
    hardware = detect_hardware()
    hardware["model_recommendations"] = recommend_models(hardware["ram_gb"])
    hardware["inference_backend"] = "Ollama local"
    hardware["gpu_acceleration_note"] = (
        "Actual GPU acceleration depends on Ollama and model compatibility."
    )
    return hardware
