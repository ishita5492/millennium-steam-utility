# Millennium Steam (v1.6.6) — Portable Workspace Helper (build e1071e00)
import json
import os
import platform

APP_METADATA = {
    "name": "Millennium Steam",
    "version": "v1.6.6",
    "build_id": "e1071e00",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]
