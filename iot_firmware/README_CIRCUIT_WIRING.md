# 🌿 EcoPulse IoT Hardware & Sensor Wiring Guide

This guide details how to assemble, wire, and flash the IoT sensor node for the **EcoPulse Smart Environmental Pollution Monitoring System**.

---

## 📋 Bill of Materials (BOM)

| Component | Function | Operating Voltage | Interface |
| :--- | :--- | :--- | :--- |
| **ESP32 DevKit V1** (or ESP8266 / Raspberry Pi) | Main Controller & Wi-Fi Client | 5V (USB) / 3.3V Logic | Wi-Fi 802.11 b/g/n |
| **MQ-135** Gas Sensor | Carbon Dioxide ($CO_2$) / Air Quality | 5V ($V_{in}$) / Analog Out | ADC Analog Pin |
| **MQ-7** Gas Sensor | Carbon Monoxide ($CO$) | 5V ($V_{in}$) / Analog Out | ADC Analog Pin |
| **DHT11 / DHT22** | Ambient Temperature & Humidity | 3.3V - 5V | Digital 1-Wire |
| **NEO-6M GPS Module** | Real-time Latitude & Longitude | 3.3V - 5V | UART Serial (TX/RX) |
| **SSD1306 0.96" OLED** (Optional) | Local Dashboard Screen (128x64) | 3.3V | I2C (SDA/SCL) |
| **Breadboard & Jumper Wires** | Prototyping Connections | - | - |

---

## ⚡ ESP32 Pin Connection Table

| Sensor / Module | Sensor Pin | ESP32 Pin | Note |
| :--- | :--- | :--- | :--- |
| **MQ-135 ($CO_2$)** | VCC | `VIN` (5V) | MQ heater requires 5V |
| | GND | `GND` | Ground |
| | A0 (Analog Out) | `GPIO 34` | ADC1 Input |
| **MQ-7 ($CO$)** | VCC | `VIN` (5V) | MQ heater requires 5V |
| | GND | `GND` | Ground |
| | A0 (Analog Out) | `GPIO 35` | ADC1 Input |
| **DHT11 / DHT22** | VCC | `3V3` or `VIN` | Power |
| | GND | `GND` | Ground |
| | DATA | `GPIO 4` | 10kΩ pull-up resistor to 3.3V recommended |
| **NEO-6M GPS** | VCC | `3V3` or `5V` | Power |
| | GND | `GND` | Ground |
| | TX | `GPIO 16` (`RX2`) | ESP32 Hardware UART2 Receive |
| | RX | `GPIO 17` (`TX2`) | ESP32 Hardware UART2 Transmit |
| **SSD1306 OLED** | VCC | `3V3` | Power |
| | GND | `GND` | Ground |
| | SDA | `GPIO 21` | I2C Data |
| | SCL | `GPIO 22` | I2C Clock |

---

## 🔌 Circuit Diagram ASCII Schematic

```
                          +-----------------------+
                          |      ESP32 DevKit     |
                          |                       |
   [MQ-135 Sensor]        |                       |
   VCC ------------------>| VIN (5V)              |
   GND ------------------>| GND                   |
   AOUT ----------------->| GPIO 34 (ADC1_CH6)    |
                          |                       |
   [MQ-7 Sensor]          |                       |
   VCC ------------------>| VIN (5V)              |
   GND ------------------>| GND                   |
   AOUT ----------------->| GPIO 35 (ADC1_CH7)    |
                          |                       |
   [DHT11/DHT22]          |                       |
   VCC ------------------>| 3V3                   |
   GND ------------------>| GND                   |
   DATA ----------------->| GPIO 4                |
                          |                       |
   [NEO-6M GPS]           |                       |
   VCC ------------------>| 3V3 / 5V              |
   GND ------------------>| GND                   |
   TX ------------------->| GPIO 16 (RX2)         |
   RX ------------------->| GPIO 17 (TX2)         |
                          |                       |
   [0.96" OLED I2C]       |                       |
   VCC ------------------>| 3V3                   |
   GND ------------------>| GND                   |
   SDA ------------------>| GPIO 21 (SDA)         |
   SCL ------------------>| GPIO 22 (SCL)         |
                          +-----------------------+
```

---

## 🚀 How to Flash Firmware in Arduino IDE

### 1. Install ESP32 Board Support
1. Open **Arduino IDE** -> **File** -> **Preferences**.
2. Add this URL to **Additional Boards Manager URLs**:
   ```
   https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
   ```
3. Go to **Tools** -> **Board** -> **Boards Manager**, search for **`esp32`** and click **Install**.

### 2. Install Required Libraries
Open **Sketch** -> **Include Library** -> **Manage Libraries...** and install:
- `ArduinoJson` (by Benoit Blanchon)
- `DHT sensor library` (by Adafruit)
- `Adafruit Unified Sensor` (by Adafruit)
- `TinyGPSPlus` (by Mikal Hart)
- `Adafruit SSD1306` (by Adafruit)
- `Adafruit GFX Library` (by Adafruit)

### 3. Configure Your Wi-Fi & Server IP
Open [`iot_firmware/esp32_sensor_node/esp32_sensor_node.ino`](file:///C:/Users/girish%20naik%20b/OneDrive/Attachments/Desktop/projects/environmental_pollution_system/iot_firmware/esp32_sensor_node/esp32_sensor_node.ino) and update lines 36-40:
```cpp
const char* WIFI_SSID     = "YOUR_WIFI_NAME";
const char* WIFI_PASSWORD = "YOUR_WIFI_PASSWORD";
const char* SERVER_URL    = "http://10.7.4.4:8000/api/reading";
```

### 4. Upload & Monitor
1. Select **Tools** -> **Board** -> **ESP32 Dev Module**.
2. Select the appropriate **COM Port** under **Tools** -> **Port**.
3. Click **Upload** (Arrow icon).
4. Open the **Serial Monitor** at **115200 baud** to see real-time sensor readings and HTTP POST confirmations.

---

## 📡 Data Payload Format Sent to Backend
Every 3 seconds, the IoT node sends an HTTP POST request to `/api/reading`:
```json
{
  "co": 0.85,
  "co2": 420.0,
  "pm25": 0.0,
  "temp": 28.4,
  "hum": 62.0,
  "latitude": 12.9716,
  "longitude": 77.5946
}
```
The server computes the **Total AQI** and automatically stores the telemetry in both Neon PostgreSQL and SQLite, streaming updates live to the **Android App** and **Web Dashboard**.
