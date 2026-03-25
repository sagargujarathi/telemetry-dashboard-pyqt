from __future__ import annotations

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QFrame, QLabel, QVBoxLayout


class StatusCard(QFrame):
    def __init__(self, title: str, default_value: str = "--") -> None:
        super().__init__()
        self.setObjectName("statusCard")

        self._title_label = QLabel(title)
        self._title_label.setObjectName("statusCardTitle")

        self._value_label = QLabel(default_value)
        self._value_label.setObjectName("statusCardValue")
        self._value_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 12, 14, 12)
        layout.setSpacing(6)
        layout.addWidget(self._title_label)
        layout.addWidget(self._value_label)

    def set_value(self, value: str) -> None:
        self._value_label.setText(value)

    def set_value_color(self, color: str) -> None:
        self._value_label.setStyleSheet(f"color: {color};")
