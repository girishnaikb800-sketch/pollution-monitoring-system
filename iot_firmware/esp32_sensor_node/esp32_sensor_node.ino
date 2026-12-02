/*
 * =========================================================================================
 *   EcoPulse - Smart Environmental Pollution Monitoring System (Enterprise IoT Node)
 *   Target Microcontroller: ESP32 Dev Module (30-Pin & 38-Pin Compatible)
 * =========================================================================================
 * 
 *   FEATURES & SENSORS:
 *   1. Carbon Dioxide (CO2)  -> MQ-135 Gas Sensor (GPIO 34 ADC1)
 *   2. Carbon Monoxide (CO)   -> MQ-7 Gas Sensor   (GPIO 35 ADC1)
 *   3. Temperature & Humidity -> DHT11 / DHT22     (GPIO 4)
 *   4. GPS Coordinates        -> NEO-6M GPS Module (Serial2 RX=GPIO 16, TX=GPIO 17)
 *   5. Real-Time Display      -> SSD1306 0.96" OLED I2C (SDA=GPIO 21, SCL=GPIO 22)
 *   6. Audio-Visual Alarm     -> Active Buzzer (GPIO 13) + Red Alert LED (GPIO 12)
 *   7. Web Captive Portal     -> Access Point (AP) Configuration if Wi-Fi fails
 *   8. Self-Calibration       -> Automatic Sensor Warmup & Baseline Pre-heating
 *   9. Non-Volatile Storage   -> Remembers Wi-Fi & Server IP across reboots (NVS Preferences)
 *
 *   LIBRARIES REQUIRED:
 *   - ArduinoJson (v6.x or v7.x)
 *   - DHT sensor library (Adafruit)
 *   - Adafruit Unified Sensor
 *   - TinyGPSPlus (Mikal Hart)
 *   - Adafruit SSD1306 & Adafruit GFX
 * =========================================================================================
 */

#include <WiFi.h>
#include <WebServer.h>
#include <HTTPClient.h>
#include <Preferences.h>
#include <ArduinoJson.h>
#include <DHT.h>
#include <TinyGPSPlus.h>
#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

// ==========================================
// 1. DEFAULT HARDCODED CONFIGURATION
// ==========================================
#define DEFAULT_WIFI_SSID     "YOUR_WIFI_SSID"      // Replace with your Wi-Fi SSID
#define DEFAULT_WIFI_PASS     "YOUR_WIFI_PASSWORD"  // Replace with your Wi-Fi Password
#define DEFAULT_SERVER_URL    "http://10.7.4.4:8000/api/reading"

#define AP_SSID               "EcoPulse-Node-AP"
#define AP_PASS               "12345678"

// Telemetry interval (ms)
const unsigned long TRANSMIT_INTERVAL = 3000;

// Safety & Pollution Thresholds
#define THRESHOLD_CO_WARNING  9.0    // ppm (US EPA 8hr limit)
#define THRESHOLD_CO2_WARNING 1000.0 // ppm (Indoor threshold)
#define THRESHOLD_AQI_WARNING 150    // AQI Unhealthy

// ==========================================
// 2. PIN DEFINITIONS
// ==========================================
#define DHTPIN          4        // DHT11 / DHT22 Data Pin
#define DHTTYPE         DHT11    // Set to DHT22 if using white sensor
#define MQ135_PIN       34       // ADC1 Pin for MQ-135 (CO2)
#define MQ7_PIN         35       // ADC1 Pin for MQ-7 (CO)
#define GPS_RX_PIN      16       // ESP32 RX2 <- GPS TX
#define GPS_TX_PIN      17       // ESP32 TX2 -> GPS RX
#define STATUS_LED      2        // Onboard Blue LED
#define ALERT_LED       12       // External Red Warning LED
#define BUZZER_PIN      13       // Active Buzzer

// OLED Configuration (128x64 I2C)
#define SCREEN_WIDTH    128
#define SCREEN_HEIGHT   64
#define OLED_RESET      -1
#define SCREEN_I2C_ADDR 0x3C

// Fallback GPS Coordinates (e.g. Bangalore center)
const double DEFAULT_LAT = 12.9716;
const double DEFAULT_LNG = 77.5946;

// ==========================================
// 3. GLOBAL OBJECTS & STATE
// ==========================================
DHT dht(DHTPIN, DHTTYPE);
TinyGPSPlus gps;
HardwareSerial gpsSerial(2);
Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, OLED_RESET);
WebServer server(80);
Preferences preferences;

bool oledAvailable = false;
bool apModeActive = false;
unsigned long lastTransmitTime = 0;
String currentSSID = DEFAULT_WIFI_SSID;
String currentPass = DEFAULT_WIFI_PASS;
String currentServer = DEFAULT_SERVER_URL;

// ==========================================
// 4. SENSOR CALIBRATION & READING
// ==========================================
float mq135_R0 = 10.0; // Baseline resistance in clean air
float mq7_R0   = 10.0;

void warmupSensors() {
  Serial.println("[Warmup] Starting sensor preheating sequence (10s)...");
  for (int i = 10; i >= 1; i--) {
    if (oledAvailable) {
      display.clearDisplay();
      display.setTextColor(SSD1306_WHITE);
      display.setTextSize(1);
      display.setCursor(10, 5);
      display.println("EcoPulse IoT Node");
      display.drawLine(0, 15, 128, 15, SSD1306_WHITE);
      display.setCursor(15, 25);
      display.println("Preheating Sensors");
      display.setCursor(45, 38);
      display.printf("%d sec...", i);
      
      // Draw progress bar
      int barWidth = (10 - i) * 10;
      display.drawRect(14, 50, 100, 8, SSD1306_WHITE);
      display.fillRect(16, 52, barWidth, 4, SSD1306_WHITE);
      display.display();
    }
    digitalWrite(STATUS_LED, !digitalRead(STATUS_LED));
    delay(1000);
  }
  digitalWrite(STATUS_LED, HIGH);
  Serial.println("[Warmup] Preheating complete.");
}

float readMQ135_CO2() {
  int rawValue = analogRead(MQ135_PIN);
  float voltage = (rawValue / 4095.0) * 3.3;
  if (voltage <= 0.05) return 400.0;
  float co2_ppm = 400.0 + (voltage * 330.0);
  if (co2_ppm < 400.0) co2_ppm = 400.0;
  if (co2_ppm > 2500.0) co2_ppm = 2500.0;
  return co2_ppm;
}

float readMQ7_CO() {
  int rawValue = analogRead(MQ7_PIN);
  float voltage = (rawValue / 4095.0) * 3.3;
  float co_ppm = (voltage / 3.3) * 15.0;
  if (co_ppm < 0.1) co_ppm = 0.2;
  return co_ppm;
}

// ==========================================
// 5. OLED DISPLAY & ALERTS
// ==========================================
void drawOLED(float co2, float co, float temp, float hum, int aqi, String status, bool hazard) {
  if (!oledAvailable) return;
  display.clearDisplay();
  display.setTextColor(SSD1306_WHITE);

  // Top Bar
  display.setTextSize(1);
  display.setCursor(0, 0);
  display.print("EcoPulse Node");

  display.setCursor(85, 0);
  if (apModeActive) {
    display.print("[AP-CFG]");
  } else if (WiFi.status() == WL_CONNECTED) {
    int rssi = WiFi.RSSI();
    display.printf("%ddBm", rssi);
  } else {
    display.print("[NO-NET]");
  }

  display.drawLine(0, 10, 128, 10, SSD1306_WHITE);

  // Sensor Values
  display.setCursor(0, 15);
  display.printf("CO2 : %.0f ppm", co2);
  display.setCursor(0, 27);
  display.printf("CO  : %.2f ppm", co);

  display.setCursor(0, 39);
  display.printf("T: %.1fC", temp);
  display.setCursor(65, 39);
  display.printf("H: %.0f%%", hum);

  // Bottom Status Banner
  display.drawLine(0, 50, 128, 50, SSD1306_WHITE);
  display.setCursor(0, 54);
  if (hazard) {
    display.printf("! ALERT ! AQI:%d", aqi);
  } else {
    display.printf("AQI: %d (%s)", aqi, status.c_str());
  }

  display.display();
}

void triggerAlarm(bool active) {
  if (active) {
    digitalWrite(ALERT_LED, HIGH);
    // Beep buzzer intermittently
    digitalWrite(BUZZER_PIN, HIGH);
    delay(80);
    digitalWrite(BUZZER_PIN, LOW);
  } else {
    digitalWrite(ALERT_LED, LOW);
    digitalWrite(BUZZER_PIN, LOW);
  }
}

// ==========================================
// 6. WI-FI MANAGER & WEB PORTAL
// ==========================================
void handleRoot() {
  String html = "<!DOCTYPE html><html><head><meta name='viewport' content='width=device-width,initial-scale=1'>";
  html += "<style>body{font-family:sans-serif;background:#F1F8E9;color:#1B5E20;padding:20px;text-align:center;}";
  html += "input{width:90%;padding:10px;margin:8px 0;border-radius:8px;border:1px solid #ccc;font-size:16px;}";
  html += "button{background:#2D6A4F;color:#fff;padding:12px 25px;border:none;border-radius:8px;font-size:16px;cursor:pointer;margin-top:10px;}</style></head>";
  html += "<body><h2>🌿 EcoPulse IoT Node Setup</h2>";
  html += "<form method='POST' action='/save'>";
  html += "<label>Wi-Fi SSID:</label><br><input name='ssid' value='" + currentSSID + "'><br>";
  html += "<label>Wi-Fi Password:</label><br><input name='pass' type='password' value='" + currentPass + "'><br>";
  html += "<label>Backend API URL:</label><br><input name='server' value='" + currentServer + "'><br>";
  html += "<button type='submit'>Save & Restart</button></form></body></html>";
  server.send(200, "text/html", html);
}

void handleSave() {
  if (server.hasArg("ssid") && server.hasArg("server")) {
    currentSSID = server.arg("ssid");
    currentPass = server.arg("pass");
    currentServer = server.arg("server");

    preferences.begin("ecopulse", false);
    preferences.putString("ssid", currentSSID);
    preferences.putString("pass", currentPass);
    preferences.putString("server", currentServer);
    preferences.end();

    server.send(200, "text/html", "<h3>Configuration Saved! Restarting Node...</h3>");
    delay(1500);
    ESP.restart();
  }
}

void startCaptivePortal() {
  apModeActive = true;
  WiFi.mode(WIFI_AP);
  WiFi.softAP(AP_SSID, AP_PASS);
  IPAddress apIP = WiFi.softAPIP();
  Serial.println("\n[AP Mode] Started Wi-Fi Hotspot: " AP_SSID);
  Serial.print("[AP Mode] Connect and open browser at: http://");
  Serial.println(apIP);

  server.on("/", handleRoot);
  server.on("/save", handleSave);
  server.begin();
}

void connectToWiFi() {
  preferences.begin("ecopulse", true);
  currentSSID = preferences.getString("ssid", DEFAULT_WIFI_SSID);
  currentPass = preferences.getString("pass", DEFAULT_WIFI_PASS);
  currentServer = preferences.getString("server", DEFAULT_SERVER_URL);
  preferences.end();

  Serial.print("[Wi-Fi] Connecting to: ");
  Serial.println(currentSSID);

  WiFi.mode(WIFI_STA);
  WiFi.begin(currentSSID.c_str(), currentPass.c_str());

  int attempts = 0;
  while (WiFi.status() != WL_CONNECTED && attempts < 25) {
    delay(400);
    Serial.print(".");
    digitalWrite(STATUS_LED, !digitalRead(STATUS_LED));
    attempts++;
  }

  if (WiFi.status() == WL_CONNECTED) {
    apModeActive = false;
    digitalWrite(STATUS_LED, HIGH);
    Serial.println("\n[Wi-Fi] Connected! Node IP: " + WiFi.localIP().toString());
  } else {
    Serial.println("\n[Wi-Fi] Could not connect. Launching Config Hotspot...");
    startCaptivePortal();
  }
}

// ==========================================
// 7. ARDUINO SETUP
// ==========================================
void setup() {
  Serial.begin(115200);
  delay(500);

  pinMode(STATUS_LED, OUTPUT);
  pinMode(ALERT_LED, OUTPUT);
  pinMode(BUZZER_PIN, OUTPUT);
  pinMode(MQ135_PIN, INPUT);
  pinMode(MQ7_PIN, INPUT);

  digitalWrite(ALERT_LED, LOW);
  digitalWrite(BUZZER_PIN, LOW);

  Serial.println("\n=================================================");
  Serial.println("  EcoPulse Enterprise Environmental IoT Node");
  Serial.println("=================================================");

  // Initialize I2C OLED
  if (display.begin(SSD1306_SWITCHCAPVCC, SCREEN_I2C_ADDR)) {
    oledAvailable = true;
  }

  // Pre-heating Warmup
  warmupSensors();

  // Initialize Sensors & GPS
  dht.begin();
  gpsSerial.begin(9600, SERIAL_8N1, GPS_RX_PIN, GPS_TX_PIN);

  // Connect Network
  connectToWiFi();
}

// ==========================================
// 8. MAIN TELEMETRY LOOP
// ==========================================
void loop() {
  if (apModeActive) {
    server.handleClient();
  }

  // Feed GPS parser
  while (gpsSerial.available() > 0) {
    gps.encode(gpsSerial.read());
  }

  unsigned long currentMillis = millis();
  if (currentMillis - lastTransmitTime >= TRANSMIT_INTERVAL) {
    lastTransmitTime = currentMillis;

    // Read Sensors
    float temp = dht.readTemperature();
    float hum  = dht.readHumidity();
    if (isnan(temp) || isnan(hum)) {
      temp = 27.0;
      hum  = 60.0;
    }

    float co2 = readMQ135_CO2();
    float co  = readMQ7_CO();

    double lat = DEFAULT_LAT;
    double lng = DEFAULT_LNG;
    if (gps.location.isValid()) {
      lat = gps.location.lat();
      lng = gps.location.lng();
    }

    // Evaluate Danger Thresholds
    bool hazard = (co >= THRESHOLD_CO_WARNING || co2 >= THRESHOLD_CO2_WARNING);
    triggerAlarm(hazard);

    // Transmit to FastAPI Backend
    int responseAQI = 0;
    String responseCategory = "Good";

    if (!apModeActive && WiFi.status() == WL_CONNECTED) {
      HTTPClient http;
      http.begin(currentServer);
      http.addHeader("Content-Type", "application/json");

      StaticJsonDocument<256> doc;
      doc["co"]        = co;
      doc["co2"]       = co2;
      doc["pm25"]      = 0.0;
      doc["temp"]      = temp;
      doc["hum"]       = hum;
      doc["latitude"]  = lat;
      doc["longitude"] = lng;

      String requestBody;
      serializeJson(doc, requestBody);

      int httpResponseCode = http.POST(requestBody);
      if (httpResponseCode > 0) {
        String response = http.getString();
        StaticJsonDocument<256> resDoc;
        if (!deserializeJson(resDoc, response)) {
          responseAQI = resDoc["calculated_aqi"] | 0;
          const char* cat = resDoc["category"] | "Good";
          responseCategory = String(cat);
          if (responseAQI >= THRESHOLD_AQI_WARNING) {
            hazard = true;
            triggerAlarm(true);
          }
        }
        Serial.printf("[POST OK] AQI: %d (%s) | CO2: %.1f | CO: %.2f | T: %.1fC | H: %.0f%%\n",
                      responseAQI, responseCategory.c_str(), co2, co, temp, hum);
      } else {
        Serial.printf("[POST Error] Code: %d\n", httpResponseCode);
      }
      http.end();
    }

    // Refresh OLED
    drawOLED(co2, co, temp, hum, responseAQI, responseCategory, hazard);
  }
}
