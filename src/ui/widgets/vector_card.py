from __future__ import annotations

from PyQt6.QtWidgets import QFrame, QGridLayout, QLabel, QProgressBar

from src.models import Vector3


class VectorCard(QFrame):
    def __init__(self, title: str, min_value: float, max_value: float) -> None:
        super().__init__()
        self.setObjectName("vectorCard")

        self._value_labels: dict[str, QLabel] = {}
        self._bars: dict[str, QProgressBar] = {}
        self._min_value = min_value
        self._max_value = max_value

        title_label = QLabel(title)
        title_label.setObjectName("vectorTitle")

        layout = QGridLayout(self)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setHorizontalSpacing(8)
        layout.setVerticalSpacing(6)
        layout.addWidget(title_label, 0, 0, 1, 3)

        for row, axis in enumerate(("x", "y", "z"), start=1):
            axis_label = QLabel(axis.upper())
            value_label = QLabel("0.00")
            bar = QProgressBar()
            bar.setRange(0, 100)
            bar.setValue(50)
            bar.setTextVisible(False)

            self._value_labels[axis] = value_label
            self._bars[axis] = bar

            layout.addWidget(axis_label, row, 0)
            layout.addWidget(value_label, row, 1)
            layout.addWidget(bar, row, 2)

        self._magnitude_label = QLabel("Magnitude: 0.00")
        self._magnitude_label.setObjectName("vectorMagnitude")
        layout.addWidget(self._magnitude_label, 4, 0, 1, 3)

    def set_vector(self, vector: Vector3) -> None:
        values = {"x": vector.x, "y": vector.y, "z": vector.z}
        for axis, value in values.items():
            self._value_labels[axis].setText(f"{value:7.2f}")
            self._bars[axis].setValue(self._scaled_to_pct(value))

        self._magnitude_label.setText(f"Magnitude: {vector.magnitude:.2f}")

    def _scaled_to_pct(self, value: float) -> int:
        clamped = min(max(value, self._min_value), self._max_value)
        span = self._max_value - self._min_value
        normalized = (clamped - self._min_value) / span
        return int(normalized * 100)
