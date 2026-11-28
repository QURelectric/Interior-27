import sys
import time
import threading
from PySide6.QtCore import QTimer
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QLabel,
    QGridLayout,
    QWidget,
)

from state import vehicle_state, state_lock


class TelemetryWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Vehicle Telemetry")
        self.resize(640, 360)

        central = QWidget()
        self.setCentralWidget(central)
        grid = QGridLayout(central)

        self.speed_label = QLabel("Speed: --")
        self.soc_label = QLabel("Battery SOC: --")
        self.motor_temp_label = QLabel("Motor Temp: --")
        self.inv_temp_label = QLabel("Inverter Temp: --")
        self.current_label = QLabel("Current: --")
        self.lap_label = QLabel("Lap: --")
        self.fault_label = QLabel("Fault: --")
        self.age_label = QLabel("Data Age: --")

        widgets = [
            self.speed_label,
            self.soc_label,
            self.motor_temp_label,
            self.inv_temp_label,
            self.current_label,
            self.lap_label,
            self.fault_label,
            self.age_label,
        ]
        for idx, widget in enumerate(widgets):
            widget.setStyleSheet("font-size: 20px; padding: 6px;")
            grid.addWidget(widget, idx // 2, idx % 2)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.refresh_telemetry)
        self.timer.start(100)  # 10 Hz UI refresh
    def refresh_telemetry(self): 
            with state_lock: 
                speed = vehicle_state["Speed"] 
                soc = vehicle_state["batterySOC"]  
                motor_t = vehicle_state["MotorTemp"] 
                inv_t = vehicle_state["InverterTemp"] 
                current = vehicle_state["Current"] 
                lap_num = vehicle_state["LapNumber"] 
                lap_time = vehicle_state["LapTime"] 
                fault_lvl = vehicle_state["FaultLevel"] 
                fault_code = vehicle_state["FaultCode"] 
                age = time.time() - vehicle_state["timestamp"] 

            self.speed_label.setText(
                f"Speed: {speed:.1f} km/h" if speed is not None else "Speed: --"
            )
            self.soc_label.setText(f"Battery SOC: {soc}%")
            self.motor_temp_label.setText(f"Motor Temp: {motor_t} °C")
            self.inv_temp_label.setText(f"Inverter Temp: {inv_t} °C")
            self.current_label.setText(
                f"Current: {current:.1f} A" if current is not None else "Current: --"
            )
            self.lap_label.setText(f"Lap {lap_num}: {lap_time:.2f}s")
            self.fault_label.setText(f"Fault: Lvl {fault_lvl} / Code {fault_code}")
            self.age_label.setText(f"Data Age: {age:.1f}s")

def main():
    app = QApplication(sys.argv)
    window = TelemetryWindow()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()