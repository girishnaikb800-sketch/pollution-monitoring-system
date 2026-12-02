/*
 * =========================================================================================
 *   EcoPulse - Smart Environmental Pollution Monitoring System (MQTT Node)
 *   Target Board: ESP32 Dev Module
 *   Protocol: MQTT (Publishes to topic: "ecopulse/sensors/telemetry")
 * =========================================================================================
 * 
 *   Required Library: PubSubClient (by Nick O'Leary)
 * =========================================================================================
 */

#include <WiFi.h>
#include <PubSubClient.h>
#include <ArduinoJson.h>
#include <DHT.h>

const char* WIFI_SSID       = "YOUR_WIFI_SSID";
const char* WIFI_PASSWORD   = "YOUR_WIFI_PASSWORD";

// MQTT Broker Settings (e.g., broker.hivemq.com, test.mosquitto.org, or your local broker)
const char* MQTT_BROKER     = "10.7.4.4"; 
const int   MQTT_PORT       = 1883;
const char* MQTT_TOPIC_PUB  = "ecopulse/sensors/telemetry";
const char* CLIENT_ID       = "ESP32_EcoPulse_Node_01";

#define DHTPIN        4
#define DHTTYPE       DHT11
#define MQ135_PIN     34
#define MQ7_PIN       35
#define STATUS_LED    2

DHT dht(DHTPIN, DHTTYPE);
WiFiClient espClient;
PubSubClient mqttClient(espClient);

unsigned long lastMsg = 0;

void setup_wifi() {
  delay(10);
  Serial.println("[Wi-Fi] Connecting to " + String(WIFI_SSID));
  WiFi.mode(WIFI_STA);
  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println("\n[Wi-Fi] Connected! IP: " + WiFi.localIP().toString());
}

void reconnect_mqtt() {
  while (!mqttClient.connected()) {
    Serial.print("[MQTT] Attempting connection to broker...");
    if (mqttClient.connect(CLIENT_ID)) {
      Serial.println(" connected!");
    } else {
      Serial.print(" failed, rc=");
      Serial.print(mqttClient.state());
      Serial.println(" retrying in 5 seconds...");
      delay(5000);
    }
  }
}

void setup() {
  Serial.begin(115200);
  pinMode(STATUS_LED, OUTPUT);
  dht.begin();
  setup_wifi();
  mqttClient.setServer(MQTT_BROKER, MQTT_PORT);
}

void loop() {
  if (!mqttClient.connected()) {
    reconnect_mqtt();
  }
  mqttClient.loop();

  unsigned long now = millis();
  if (now - lastMsg > 3000) {
    lastMsg = now;

    float temp = dht.readTemperature();
    float hum  = dht.readHumidity();
    if (isnan(temp)) temp = 27.0;
    if (isnan(hum)) hum = 60.0;

    int raw135 = analogRead(MQ135_PIN);
    float co2 = 400.0 + ((raw135 / 4095.0) * 3.3 * 330.0);

    int raw7 = analogRead(MQ7_PIN);
    float co = ((raw7 / 4095.0) * 3.3 / 3.3) * 15.0;

    StaticJsonDocument<256> doc;
    doc["node_id"]   = CLIENT_ID;
    doc["co"]        = round(co * 100.0) / 100.0;
    doc["co2"]       = round(co2 * 10.0) / 10.0;
    doc["temp"]      = round(temp * 10.0) / 10.0;
    doc["hum"]       = round(hum * 10.0) / 10.0;
    doc["latitude"]  = 12.9716;
    doc["longitude"] = 77.5946;

    char buffer[256];
    serializeJson(doc, buffer);
    mqttClient.publish(MQTT_TOPIC_PUB, buffer);
    Serial.println("[MQTT Published] " + String(buffer));
  }
}
