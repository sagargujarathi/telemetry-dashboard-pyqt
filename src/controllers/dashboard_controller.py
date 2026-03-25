from __future__ import annotations

from PyQt6.QtCore import QObject, QTimer, pyqtSignal

from src.data import IMUSimulator
from src.models import IMUSample


class DashboardController(QObject):
    sample_ready = pyqtSignal(IMUSample)

    def __init__(self, update_interval_ms: int, parent: QObject | None = None) -> None:
        super().__init__(parent)
        self._simulator = IMUSimulator()
        self._timer = QTimer(self)
        self._timer.setInterval(update_interval_ms)
        self._timer.timeout.connect(self._tick)

    def start(self) -> None:
        self._timer.start()

    def stop(self) -> None:
        self._timer.stop()

    def toggle(self) -> bool:
        if self._timer.isActive():
            self.stop()
            return False

        self.start()
        return True

    def is_running(self) -> bool:
        return self._timer.isActive()

    def _tick(self) -> None:
        sample = self._simulator.next_sample()
        self.sample_ready.emit(sample)
