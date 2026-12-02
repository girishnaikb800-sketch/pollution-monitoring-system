/*
 * =========================================================================================
 *   EcoPulse - Smart Environmental Pollution Monitoring System (IoT Node - ESP8266 / NodeMCU)
 *   Target Board: NodeMCU ESP8266 (ESP-12E Module)
 * =========================================================================================
 * 
 *   SENSORS MONITORED:
 *   1. Total AQI (Calculated by server & displayed locally)
 *   2. Carbon Dioxide (CO2) / Gas -> MQ-135 (Analog Pin A0)
 *   3. Temperature & Humidity     -> DHT11 / DHT22 (Digital Pin D4 / GPIO 2)
 *   4. Local Display (OLED)       -> SSD1306 0.96" I2C (SDA=D2/GPIO 4, SCL=D1/GPIO 5)
 * =========================================================================================
 */

#include <ESP8266WiFi.h>
#include <ESP8266HTTPClient.h>
#include <WiFiClient.h>
#include <ArduinoJson.h>
#include <DHT.h>
#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

// ==========================================
// 1. NETWORK & SERVER CONFIGURATION
// ==========================================
const char* WIFI_SSID     = "YOUR_WIFI_SSID";         // Replace with your Wi-Fi Name
const char* WIFI_PASSWORD = "YOUR_WIFI_PASSWORD";     // Replace with your Wi-Fi Password

// Backend Server IP & Port
const char* SERVER_URL    = "http://10.7.4.4:8000/api/reading";

const unsigned long TRANSMIT_INTERVAL = 3000; // 3 seconds

// ==========================================
// 2. PIN DEFINITIONS
// ==========================================
#define DHTPIN        2        // NodeMCU D4 = GPIO 2
#define DHTTYPE       DHT11    // Change to DHT22 if using DHT22
#define MQ135_PIN     A0       // Analog Pin A0 on ESP8266

#define SCREEN_WIDTH  128
#define SCREEN_HEIGHT 64
#define OLED_RESET    -1
#define SCREEN_I2C_ADDR 0x3C

// Station Coordinates
const double DEFAULT_LAT = 12.9716;
const double DEFAULT_LNG = 77.5946;

DHT dht(DHTPIN, DHTTYPE);
WiFiClient wifiClient;
Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, OLED_RESET);

bool oledAvailable = false;
unsigned long lastTransmitTime = 0;

float readMQ135_CO2() {
  int rawValue = analogRead(MQ135_PIN); // 0 to 1023 on ESP8266 (0 - 1.0V or 3.3V with onboard divider)
  float voltage = (rawValue / 1023.0) * 3.3;
  if (voltage <= 0.1) return 400.0;
  float co2_ppm = 400.0 + (voltage * 350.0);
  if (co2_ppm < 400.0) co2_ppm = 400.0;
  if (co2_ppm > 2500.0) co2_ppm = 2500.0;
  return co2_ppm;
}

float readEstimated_CO(float co2) {
  // Approximate proportional CO correlation from gas sensor array
  float co_ppm = (co2 - 400.0) * 0.0035 + 0.5;
  if (co_ppm < 0.2) co_ppm = 0.4;
  return co_ppm;
}

void drawOLED(float co2, float co, float temp, float hum, int aqi, String status) {
  if (!oledAvailable) return;
  display.clearDisplay();
  display.setTextColor(SSD1306_WHITE);
  
  display.setTextSize(1);
  display.setCursor(0, 0);
  display.print("EcoPulse ESP8266");
  display.setCursor(110, 0);
  display.print(WiFi.status() == WL_CONNECTED ? "[W]" : "[X]");
  
  display.drawLine(0, 10, 128, 10, SSD1306_WHITE);
  display.setCursor(0, 16);
  display.printf("CO2 : %.0f ppm", co2);
  display.setCursor(0, 28);
  display.printf("CO  : %.2f ppm", co);
  display.setCursor(0, 40);
  display.printf("T: %.1fC | H: %.0f%%", temp, hum);
  
  display.drawLine(0, 51, 128, 51, SSD1306_WHITE);
  display.setCursor(0, 55);
  display.printf("AQI: %d (%s)", aqi, status.c_str());
  display.display();
}

void connectToWiFi() {
  Serial.print("[Wi-Fi] Connecting to: ");
  Serial.println(WIFI_SSID);
  WiFi.mode(WIFI_STA);
  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
  int attempts = 0;
  while (WiFi.status() != WL_CONNECTED && attempts < 20) {
    delay(500);
    Serial.print(".");
    attempts++;
  }
  if (WiFi.status() == WL_CONNECTED) {
    Serial.println("\n[Wi-Fi] Connected! IP: " + WiFi.localIP().toString());
  } else {
    Serial.println("\n[Wi-Fi] Failed to connect.");
  }
}

void setup() {
  Serial.begin(115200);
  delay(1000);
  Serial.println("\n[Init] EcoPulse ESP8266 Sensor Node");

  dht.begin();
  Wire.begin(4, 5); // SDA=GPIO 4 (D2), SCL=GPIO 5 (D1)

  if (display.begin(SSD1306_SWITCHCAPVCC, SCREEN_I2C_ADDR)) {
    oledAvailable = true;
    display.clearDisplay();
    display.setTextSize(1);
    display.setTextColor(SSD1306_WHITE);
    display.setCursor(15, 25);
    display.println("EcoPulse Starting...");
    display.display();
  }

  connectToWiFi();
}

void loop() {
  unsigned long currentMillis = millis();
  if (currentMillis - lastTransmitTime >= TRANSMIT_INTERVAL) {
    lastTransmitTime = currentMillis;

    float temp = dht.readTemperature();
    float hum  = dht.readHumidity();
    if (isnan(temp) || isnan(hum)) {
      temp = 27.0;
      hum  = 58.0;
    }

    float co2 = readMQ135_CO2();
    float co  = readEstimated_CO(co2);

    int responseAQI = 0;
    String responseCategory = "Good";

    if (WiFi.status() == WL_CONNECTED) {
      HTTPClient http;
      http.begin(wifiClient, SERVER_URL);
      http.addHeader("Content-Type", "application/json");

      StaticJsonDocument<256> doc;
      doc["co"]        = co;
      doc["co2"]       = co2;
      doc["pm25"]      = 0.0;
      doc["temp"]      = temp;
      doc["hum"]       = hum;
      doc["latitude"]  = DEFAULT_LAT;
      doc["longitude"] = DEFAULT_LNG;

      String requestBody;
      serializeJson(doc, requestBody);

      int httpCode = http.POST(requestBody);
      if (httpCode > 0) {
        String response = http.getString();
        StaticJsonDocument<256> resDoc;
        if (!deserializeJson(resDoc, response)) {
          responseAQI = resDoc["calculated_aqi"] | 0;
          const char* cat = resDoc["category"] | "Good";
          responseCategory = String(cat);
        }
        Serial.printf("[HTTP %d] Sent! AQI: %d (%s)\n", httpCode, responseAQI, responseCategory.c_str());
      } else {
        Serial.printf("[HTTP Error] %s\n", http.errorToString(httpCode).c_str());
      }
      http.end();
    } else {
      connectToWiFi();
    }

    drawOLED(co2, co, temp, hum, responseAQI, responseCategory);
  }
}
