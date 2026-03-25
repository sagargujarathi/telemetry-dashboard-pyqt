from __future__ import annotations

from dataclasses import dataclass

from .vector3 import Vector3


@dataclass(frozen=True)
class IMUSample:
    timestamp: float
    acceleration: Vector3
    gyroscope: Vector3
    orientation: Vector3
    temperature_c: float
    battery_pct: float
    status: str
