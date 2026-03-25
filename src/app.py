from __future__ import annotations

import sys

from PyQt6.QtWidgets import QApplication

from src.config import APP_TITLE, UPDATE_INTERVAL_MS
from src.controllers import DashboardController
from src.ui import DashboardWindow
from src.ui.styles import APP_STYLESHEET


def run() -> int:
    app = QApplication(sys.argv)
    app.setApplicationName(APP_TITLE)
    app.setStyleSheet(APP_STYLESHEET)

    window = DashboardWindow()
    controller = DashboardController(update_interval_ms=UPDATE_INTERVAL_MS, parent=window)

    window.bind_controller(controller)
    controller.start()
    window.show()

    return app.exec()
