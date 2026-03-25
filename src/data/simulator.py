from __future__ import annotations

import math
import random
from time import perf_counter

from src.models import IMUSample, Vector3


class IMUSimulator:

    def __init__(self) -> None:
        self._start_time = perf_counter()
        self._battery = 100.0

    def next_sample(self) -> IMUSample:
        now = perf_counter()
        t = now - self._start_time

        acceleration = Vector3(
            x=0.4 * math.sin(t * 1.1) + self._noise(0.06),
            y=0.5 * math.sin(t * 0.7 + 1.2) + self._noise(0.06),
            z=9.81 + 0.2 * math.sin(t * 0.3) + self._noise(0.03),
        )

        gyroscope = Vector3(
            x=25 * math.sin(t * 0.9) + self._noise(0.8),
            y=18 * math.sin(t * 0.6 + 0.4) + self._noise(0.8),
            z=30 * math.sin(t * 0.45 + 0.8) + self._noise(0.8),
        )

        orientation = Vector3(
            x=20 * math.sin(t * 0.22),
            y=35 * math.sin(t * 0.15 + 1.0),
            z=(t * 20) % 360,
        )

        temperature_c = 34.0 + 1.3 * math.sin(t * 0.12) + self._noise(0.08)
        self._battery = max(0.0, self._battery - 0.0006)
        status = self._compute_status(temperature_c, self._battery)

        return IMUSample(
            timestamp=t,
            acceleration=acceleration,
            gyroscope=gyroscope,
            orientation=orientation,
            temperature_c=temperature_c,
            battery_pct=self._battery,
            status=status,
        )

    @staticmethod
    def _noise(scale: float) -> float:
        return random.gauss(0, scale)

    @staticmethod
    def _compute_status(temperature_c: float, battery_pct: float) -> str:
        if temperature_c > 38 or battery_pct < 12:
            return "CRITICAL"
        if temperature_c > 36.5 or battery_pct < 30:
            return "WARN"
        return "OK"
