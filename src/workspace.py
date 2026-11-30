# Tux Paint (v2.4.5) — Portable Workspace Helper (build 3d18d3af)
import json
import os
import platform

APP_METADATA = {
    "name": "Tux Paint",
    "version": "v2.4.5",
    "build_id": "3d18d3af",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]
