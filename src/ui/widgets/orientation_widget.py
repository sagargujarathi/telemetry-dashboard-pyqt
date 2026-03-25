from __future__ import annotations

from PyQt6.QtWidgets import QFrame, QGridLayout, QLabel, QProgressBar

from src.models import Vector3


class OrientationWidget(QFrame):
    def __init__(self) -> None:
        super().__init__()
        self.setObjectName("orientationCard")

        title = QLabel("Orientation")
        title.setObjectName("vectorTitle")

        self._pitch_value = QLabel("0.0 deg")
        self._roll_value = QLabel("0.0 deg")
        self._yaw_value = QLabel("0.0 deg")

        self._pitch_bar = self._make_bar()
        self._roll_bar = self._make_bar()
        self._yaw_bar = self._make_bar(0, 360)

        layout = QGridLayout(self)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setHorizontalSpacing(8)
        layout.setVerticalSpacing(6)

        layout.addWidget(title, 0, 0, 1, 3)
        layout.addWidget(QLabel("Pitch"), 1, 0)
        layout.addWidget(self._pitch_value, 1, 1)
        layout.addWidget(self._pitch_bar, 1, 2)

        layout.addWidget(QLabel("Roll"), 2, 0)
        layout.addWidget(self._roll_value, 2, 1)
        layout.addWidget(self._roll_bar, 2, 2)

        layout.addWidget(QLabel("Yaw"), 3, 0)
        layout.addWidget(self._yaw_value, 3, 1)
        layout.addWidget(self._yaw_bar, 3, 2)

    def set_orientation(self, orientation: Vector3) -> None:
        pitch = orientation.y
        roll = orientation.x
        yaw = orientation.z

        self._pitch_value.setText(f"{pitch:6.1f} deg")
        self._roll_value.setText(f"{roll:6.1f} deg")
        self._yaw_value.setText(f"{yaw:6.1f} deg")

        self._pitch_bar.setValue(int(self._to_progress(pitch, -90, 90)))
        self._roll_bar.setValue(int(self._to_progress(roll, -90, 90)))
        self._yaw_bar.setValue(int(yaw) % 360)

    @staticmethod
    def _make_bar(min_value: int = 0, max_value: int = 100) -> QProgressBar:
        bar = QProgressBar()
        bar.setRange(min_value, max_value)
        bar.setTextVisible(False)
        return bar

    @staticmethod
    def _to_progress(value: float, min_value: float, max_value: float) -> float:
        clamped = max(min(value, max_value), min_value)
        normalized = (clamped - min_value) / (max_value - min_value)
        return normalized * 100
