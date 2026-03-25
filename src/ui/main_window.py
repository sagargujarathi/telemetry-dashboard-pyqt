from __future__ import annotations

from collections import deque
from statistics import mean

from PyQt6.QtWidgets import (
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from src.config import APP_TITLE, PLOT_HISTORY_SIZE, STATUS_COLORS
from src.models import IMUSample
from src.ui.widgets import OrientationWidget, StatusCard, TimeSeriesPlot, VectorCard


class DashboardWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setMinimumSize(1320, 820)

        self._sample_intervals = deque(maxlen=40)
        self._last_timestamp: float | None = None

        self._status_text = StatusCard("System Status")
        self._battery_card = StatusCard("Battery")
        self._temperature_card = StatusCard("Temperature")
        self._sample_rate_card = StatusCard("Sample Rate")
        self._phase_card = StatusCard("Mission Phase", "Nominal")
        self._source_card = StatusCard("Data Source", "Simulator")

        self._accel_vector = VectorCard("Acceleration (m/s^2)", min_value=-12, max_value=12)
        self._gyro_vector = VectorCard("Gyroscope (deg/s)", min_value=-45, max_value=45)
        self._orientation_vector = OrientationWidget()

        self._accel_plot = TimeSeriesPlot("Acceleration", "m/s^2", history_size=PLOT_HISTORY_SIZE)
        self._gyro_plot = TimeSeriesPlot("Gyroscope", "deg/s", history_size=PLOT_HISTORY_SIZE)
        self._orientation_plot = TimeSeriesPlot("Orientation", "deg", history_size=PLOT_HISTORY_SIZE)

        self._toggle_button = QPushButton("Pause Stream")
        self._time_label = QLabel("Time: 0.0 s")
        self._time_label.setObjectName("timeLabel")

        self._build_ui()

    def bind_controller(self, controller) -> None:
        controller.sample_ready.connect(self.on_new_sample)
        self._toggle_button.clicked.connect(
            lambda: self._on_toggle_requested(controller)
        )

    def on_new_sample(self, sample: IMUSample) -> None:
        self._time_label.setText(f"Time: {sample.timestamp:8.1f} s")

        self._status_text.set_value(sample.status)
        self._status_text.set_value_color(STATUS_COLORS.get(sample.status, "#f7fbff"))
        self._battery_card.set_value(f"{sample.battery_pct:5.1f}%")
        self._battery_card.set_value_color(self._battery_color(sample.battery_pct))
        self._temperature_card.set_value(f"{sample.temperature_c:5.2f} C")
        self._phase_card.set_value(self._flight_phase(sample.timestamp))

        self._update_sample_rate(sample.timestamp)

        self._accel_vector.set_vector(sample.acceleration)
        self._gyro_vector.set_vector(sample.gyroscope)
        self._orientation_vector.set_orientation(sample.orientation)

        self._accel_plot.append(sample.timestamp, *sample.acceleration.as_tuple())
        self._gyro_plot.append(sample.timestamp, *sample.gyroscope.as_tuple())
        self._orientation_plot.append(sample.timestamp, *sample.orientation.as_tuple())

    def _build_ui(self) -> None:
        self.setWindowTitle(APP_TITLE)

        root = QWidget()
        self.setCentralWidget(root)

        page = QVBoxLayout(root)
        page.setContentsMargins(14, 14, 14, 14)
        page.setSpacing(10)

        page.addLayout(self._build_header())

        body = QGridLayout()
        body.setHorizontalSpacing(12)
        body.setVerticalSpacing(12)

        side_panel = QFrame()
        side_panel.setObjectName("sidePanel")
        side_layout = QVBoxLayout(side_panel)
        side_layout.setContentsMargins(12, 12, 12, 12)
        side_layout.setSpacing(10)

        section_label = QLabel("Live Session")
        section_label.setObjectName("sectionLabel")
        side_layout.addWidget(section_label)
        side_layout.addWidget(self._status_text)
        side_layout.addWidget(self._phase_card)
        side_layout.addWidget(self._battery_card)
        side_layout.addWidget(self._temperature_card)
        side_layout.addWidget(self._sample_rate_card)
        side_layout.addWidget(self._source_card)
        side_layout.addStretch(1)

        body.addWidget(side_panel, 0, 0, 2, 1)
        body.addWidget(self._accel_plot, 0, 1)
        body.addWidget(self._gyro_plot, 0, 2)
        body.addWidget(self._orientation_plot, 1, 1, 1, 2)

        vectors_row = QHBoxLayout()
        vectors_row.setSpacing(12)
        vectors_row.addWidget(self._accel_vector)
        vectors_row.addWidget(self._gyro_vector)
        vectors_row.addWidget(self._orientation_vector)
        body.addLayout(vectors_row, 2, 0, 1, 3)

        body.setColumnStretch(0, 1)
        body.setColumnStretch(1, 2)
        body.setColumnStretch(2, 2)
        body.setRowStretch(0, 3)
        body.setRowStretch(1, 3)
        body.setRowStretch(2, 2)

        page.addLayout(body, stretch=1)

    def _build_header(self) -> QHBoxLayout:
        title = QLabel("IMU Telemetry Dashboard")
        title.setObjectName("headerTitle")


        left = QVBoxLayout()
        left.setSpacing(3)
        left.addWidget(title)

        actions = QHBoxLayout()
        actions.setSpacing(8)
        actions.addWidget(self._time_label)
        actions.addWidget(self._toggle_button)

        row = QHBoxLayout()
        row.addLayout(left)
        row.addStretch(1)
        row.addLayout(actions)
        return row

    def _update_sample_rate(self, timestamp: float) -> None:
        if self._last_timestamp is not None:
            dt = timestamp - self._last_timestamp
            if dt > 0:
                self._sample_intervals.append(dt)

        self._last_timestamp = timestamp

        if self._sample_intervals:
            avg_dt = mean(self._sample_intervals)
            hz = 1 / avg_dt
            self._sample_rate_card.set_value(f"{hz:5.1f} Hz")

    def _on_toggle_requested(self, controller) -> None:
        running = controller.toggle()
        self._toggle_button.setText("Pause Stream" if running else "Resume Stream")

    @staticmethod
    def _battery_color(level: float) -> str:
        if level < 15:
            return "#ff6b6b"
        if level < 35:
            return "#ffbe55"
        return "#7bd88f"

    @staticmethod
    def _flight_phase(timestamp: float) -> str:
        cycle_s = int(timestamp) % 36
        if cycle_s < 12:
            return "Takeoff Window"
        if cycle_s < 24:
            return "Cruise Scan"
        return "Attitude Trim"
