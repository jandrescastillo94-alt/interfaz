"""
Interfaz simple con botones Start/Stop para controlar un robot con ESP32-S3.

El ESP32-S3 debe correr el firmware de firmware/esp32s3_robot/esp32s3_robot.ino,
que expone un servidor HTTP con los endpoints /start, /stop y /status.

Uso:
    pip install -r requirements.txt
    python robot_control_ui.py
"""

import threading
import tkinter as tk
from tkinter import ttk

import requests

DEFAULT_IP = "192.168.4.1"
DEFAULT_PORT = "80"
REQUEST_TIMEOUT = 3  # segundos


class RobotControlUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Control de Robot ESP32-S3")
        self.root.resizable(False, False)

        frame = ttk.Frame(root, padding=16)
        frame.grid()

        ttk.Label(frame, text="IP del ESP32-S3:").grid(column=0, row=0, sticky="w")
        self.ip_var = tk.StringVar(value=DEFAULT_IP)
        ttk.Entry(frame, textvariable=self.ip_var, width=16).grid(column=1, row=0, sticky="w")

        ttk.Label(frame, text="Puerto:").grid(column=0, row=1, sticky="w")
        self.port_var = tk.StringVar(value=DEFAULT_PORT)
        ttk.Entry(frame, textvariable=self.port_var, width=16).grid(column=1, row=1, sticky="w")

        button_frame = ttk.Frame(frame, padding=(0, 16))
        button_frame.grid(column=0, row=2, columnspan=2)

        self.start_button = tk.Button(
            button_frame, text="START", width=12, height=2,
            bg="#2e7d32", fg="white", font=("Arial", 12, "bold"),
            command=self.on_start,
        )
        self.start_button.grid(column=0, row=0, padx=8)

        self.stop_button = tk.Button(
            button_frame, text="STOP", width=12, height=2,
            bg="#c62828", fg="white", font=("Arial", 12, "bold"),
            command=self.on_stop,
        )
        self.stop_button.grid(column=1, row=0, padx=8)

        self.status_var = tk.StringVar(value="Listo")
        ttk.Label(frame, textvariable=self.status_var, foreground="gray").grid(
            column=0, row=3, columnspan=2, pady=(8, 0)
        )

    def _base_url(self):
        return f"http://{self.ip_var.get().strip()}:{self.port_var.get().strip()}"

    def _send_command(self, endpoint, label):
        self.status_var.set(f"Enviando {label}...")
        try:
            response = requests.get(f"{self._base_url()}/{endpoint}", timeout=REQUEST_TIMEOUT)
            if response.status_code == 200:
                self.status_var.set(f"{label} OK")
            else:
                self.status_var.set(f"{label} fallo: HTTP {response.status_code}")
        except requests.exceptions.RequestException as exc:
            self.status_var.set(f"Error de conexion: {exc}")

    def on_start(self):
        threading.Thread(target=self._send_command, args=("start", "START"), daemon=True).start()

    def on_stop(self):
        threading.Thread(target=self._send_command, args=("stop", "STOP"), daemon=True).start()


def main():
    root = tk.Tk()
    RobotControlUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
