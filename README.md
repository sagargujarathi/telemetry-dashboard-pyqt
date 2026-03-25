#IMU Dashboard

PyQt-based telemetry dashboard for real-time visualization of simulated IMU data:
- Acceleration (X, Y, Z)
- Gyroscope (X, Y, Z)
- Orientation (Roll, Pitch, Yaw)

Application is modular and organized for readability and maintainability.

## Project Structure

```text
.
|-- main.py
|-- requirements.txt
|-- README.md
`-- src/
    `-- imu_dashboard/
        |-- app.py
        |-- config.py
        |-- controllers/
        |   |-- __init__.py
        |   `-- dashboard_controller.py
        |-- data/
        |   |-- __init__.py
        |   `-- simulator.py
        |-- models/
        |   |-- __init__.py
        |   |-- imu_sample.py
        |   `-- vector3.py
        `-- ui/
            |-- __init__.py
            |-- main_window.py
            |-- styles.py
            `-- widgets/
                |-- __init__.py
                |-- orientation_widget.py
                |-- status_card.py
                |-- timeseries_plot.py
                `-- vector_card.py
```

## Setup

1. Create and activate a virtual environment.

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies.

```bash
pip install -r requirements.txt
```

## Run

```bash
python main.py
```