from __future__ import annotations

from collections import deque

import pyqtgraph as pg

from src.config import AXIS_COLORS


class TimeSeriesPlot(pg.PlotWidget):
    def __init__(self, title: str, y_label: str, history_size: int) -> None:
        super().__init__()
        self._history_size = history_size
        self._time = deque(maxlen=history_size)
        self._axis_data = {
            "x": deque(maxlen=history_size),
            "y": deque(maxlen=history_size),
            "z": deque(maxlen=history_size),
        }

        self.setBackground("#fbf8f2")
        self.showGrid(x=True, y=True, alpha=0.24)
        self.setMenuEnabled(False)
        self.setMouseEnabled(x=False, y=False)
        self.setAntialiasing(True)
        self.addLegend(offset=(10, 10))
        self.setLabel("left", y_label)
        self.setLabel("bottom", "Time (s)")
        self.setTitle(f"<span style='color:#2b3d5f; font-size:13pt'>{title}</span>")

        axis_pen = pg.mkPen(color="#a99876", width=1)
        self.getAxis("left").setPen(axis_pen)
        self.getAxis("left").setTextPen(axis_pen)
        self.getAxis("bottom").setPen(axis_pen)
        self.getAxis("bottom").setTextPen(axis_pen)

        self._curves = {
            axis: self.plot(
                name=axis.upper(),
                pen=pg.mkPen(color=color, width=2),
            )
            for axis, color in AXIS_COLORS.items()
        }

    def append(self, timestamp: float, x: float, y: float, z: float) -> None:
        self._time.append(timestamp)
        self._axis_data["x"].append(x)
        self._axis_data["y"].append(y)
        self._axis_data["z"].append(z)

        x_data = list(self._time)
        self._curves["x"].setData(x_data, list(self._axis_data["x"]))
        self._curves["y"].setData(x_data, list(self._axis_data["y"]))
        self._curves["z"].setData(x_data, list(self._axis_data["z"]))

        if x_data:
            right = x_data[-1]
            left = max(0.0, right - 15.0)
            self.setXRange(left, right, padding=0.02)
