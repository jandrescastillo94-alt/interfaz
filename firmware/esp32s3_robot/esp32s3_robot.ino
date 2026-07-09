/*
 * Firmware ESP32-S3: recibe comandos START/STOP por WiFi (HTTP)
 * y controla un motor a traves de un driver tipo L298N/TB6612.
 *
 * Endpoints:
 *   GET /start  -> arranca el/los motores
 *   GET /stop   -> detiene el/los motores
 *   GET /status -> devuelve "RUNNING" o "STOPPED"
 *
 * Ajusta WIFI_SSID / WIFI_PASSWORD y los pines del driver de motor
 * segun tu robot antes de subir el sketch.
 */

#include <WiFi.h>
#include <WebServer.h>

// ---- Configuracion WiFi ----
const char *WIFI_SSID = "TU_RED_WIFI";
const char *WIFI_PASSWORD = "TU_PASSWORD";

// ---- Pines del driver de motor (ajustar segun cableado) ----
const int MOTOR_IN1 = 4;
const int MOTOR_IN2 = 5;
const int MOTOR_ENA = 6; // PWM, velocidad
const int MOTOR_SPEED = 200; // 0-255

WebServer server(80);
bool robotRunning = false;

void motorStart() {
  digitalWrite(MOTOR_IN1, HIGH);
  digitalWrite(MOTOR_IN2, LOW);
  analogWrite(MOTOR_ENA, MOTOR_SPEED);
  robotRunning = true;
}

void motorStop() {
  digitalWrite(MOTOR_IN1, LOW);
  digitalWrite(MOTOR_IN2, LOW);
  analogWrite(MOTOR_ENA, 0);
  robotRunning = false;
}

void handleStart() {
  motorStart();
  Serial.println("Comando recibido: START");
  server.send(200, "text/plain", "OK");
}

void handleStop() {
  motorStop();
  Serial.println("Comando recibido: STOP");
  server.send(200, "text/plain", "OK");
}

void handleStatus() {
  server.send(200, "text/plain", robotRunning ? "RUNNING" : "STOPPED");
}

void setup() {
  Serial.begin(115200);

  pinMode(MOTOR_IN1, OUTPUT);
  pinMode(MOTOR_IN2, OUTPUT);
  pinMode(MOTOR_ENA, OUTPUT);
  motorStop();

  WiFi.mode(WIFI_STA);
  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
  Serial.print("Conectando a WiFi");
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println();
  Serial.print("Conectado. IP del ESP32-S3: ");
  Serial.println(WiFi.localIP());

  server.on("/start", HTTP_GET, handleStart);
  server.on("/stop", HTTP_GET, handleStop);
  server.on("/status", HTTP_GET, handleStatus);
  server.begin();
  Serial.println("Servidor HTTP iniciado");
}

void loop() {
  server.handleClient();
}
