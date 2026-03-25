from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Vector3:
    x: float
    y: float
    z: float

    @property
    def magnitude(self) -> float:
        return (self.x ** 2 + self.y ** 2 + self.z ** 2) ** 0.5

    def as_tuple(self) -> tuple[float, float, float]:
        return self.x, self.y, self.z
