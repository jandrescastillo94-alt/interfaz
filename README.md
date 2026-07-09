# Control de Robot con ESP32-S3

Interfaz simple en Python (Tkinter) con botones **START** y **STOP** para
controlar un robot basado en ESP32-S3 a traves de WiFi.

## Estructura

- `firmware/esp32s3_robot/esp32s3_robot.ino`: sketch de Arduino para el
  ESP32-S3. Conecta el robot a tu red WiFi y expone un servidor HTTP con
  los endpoints `/start`, `/stop` y `/status` para controlar el motor.
- `python/robot_control_ui.py`: interfaz grafica con botones Start/Stop
  que envia peticiones HTTP al ESP32-S3.
- `python/requirements.txt`: dependencias de Python.

## Uso

### 1. Firmware (ESP32-S3)

1. Abre `firmware/esp32s3_robot/esp32s3_robot.ino` en el IDE de Arduino
   (con soporte para ESP32 instalado).
2. Edita `WIFI_SSID` y `WIFI_PASSWORD` con los datos de tu red.
3. Ajusta los pines `MOTOR_IN1`, `MOTOR_IN2` y `MOTOR_ENA` segun el
   cableado de tu driver de motor (por defecto pensado para un driver
   tipo L298N/TB6612).
4. Sube el sketch al ESP32-S3. Abre el Monitor Serie a 115200 baudios
   para ver la IP asignada al robot.

### 2. Interfaz Python

```bash
cd python
pip install -r requirements.txt
python robot_control_ui.py
```

En la interfaz, escribe la IP que mostro el ESP32-S3 por el Monitor
Serie y usa los botones **START** / **STOP** para arrancar y detener
el robot.
