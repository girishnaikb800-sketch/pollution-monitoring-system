#!/usr/bin/env python3
"""
=========================================================================================
  EcoPulse - Smart Environmental Pollution Monitoring System (Raspberry Pi Node)
  Hardware: Raspberry Pi 3/4/5/Zero 2W + ADS1115 ADC + DHT22/DHT11 + NEO-6M GPS (UART)
=========================================================================================

Dependencies:
    pip3 install requests adafruit-circuitpython-dht adafruit-circuitpython-ads1x15 pynmea2 pyserial
"""

import time
import json
import sys
import serial
import requests

# Optional hardware libraries (gracefully handled if running without physical hardware)
try:
    import board
    import busio
    import adafruit_dht
    import adafruit_ads1x15.ads1115 as ADS
    from adafruit_ads1x15.analog_in import AnalogIn
    import pynmea2
    HAS_HARDWARE_LIBS = True
except ImportError:
    HAS_HARDWARE_LIBS = False
    print("[Notice] Running in simulation/fallback mode. Install adafruit-circuitpython libs on Raspberry Pi.")

# ==========================================
# 1. CONFIGURATION
# ==========================================
BACKEND_URL = "http://10.7.4.4:8000/api/reading"  # Replace with backend IP
TRANSMIT_INTERVAL = 3.0                         # Seconds

# Default / Fallback GPS (e.g. Bangalore center)
DEFAULT_LAT = 12.9716
DEFAULT_LNG = 77.5946

# Serial port for NEO-6M GPS on Raspberry Pi
GPS_PORT = "/dev/ttyS0"
GPS_BAUD = 9600

# ==========================================
# 2. SENSOR INITIALIZATION
# ==========================================
dht_sensor = None
adc_co2_chan = None
adc_co_chan = None
gps_serial = None

if HAS_HARDWARE_LIBS:
    try:
        # DHT22 on GPIO 4 (Pin 7)
        dht_sensor = adafruit_dht.DHT22(board.D4)
        print("[Init] DHT22 sensor initialized on GPIO 4.")
    except Exception as e:
        print(f"[Warn] DHT init failed: {e}")

    try:
        # I2C Bus and ADS1115 16-bit ADC
        i2c = busio.I2C(board.SCL, board.SDA)
        ads = ADS.ADS1115(i2c)
        adc_co2_chan = AnalogIn(ads, ADS.P0) # Channel 0 for MQ-135
        adc_co_chan  = AnalogIn(ads, ADS.P1) # Channel 1 for MQ-7
        print("[Init] ADS1115 ADC initialized on I2C.")
    except Exception as e:
        print(f"[Warn] ADS1115 init failed: {e}")

    try:
        gps_serial = serial.Serial(GPS_PORT, baudrate=GPS_BAUD, timeout=0.5)
        print(f"[Init] GPS UART initialized on {GPS_PORT}.")
    except Exception as e:
        print(f"[Warn] GPS serial init failed: {e}")

# ==========================================
# 3. READING FUNCTIONS
# ==========================================
def read_dht():
    if dht_sensor:
        try:
            temp = dht_sensor.temperature
            hum = dht_sensor.humidity
            if temp is not None and hum is not None:
                return round(temp, 1), round(hum, 1)
        except RuntimeError:
            pass # Transient reading error common with DHT sensors
    return 27.2, 58.5 # Fallback

def read_gas_sensors():
    co2_ppm = 415.0
    co_ppm = 0.8
    if adc_co2_chan and adc_co_chan:
        try:
            # MQ-135 reading from ADS1115
            volts_co2 = adc_co2_chan.voltage
            co2_ppm = max(400.0, 400.0 + (volts_co2 * 320.0))
            
            # MQ-7 reading from ADS1115
            volts_co = adc_co_chan.voltage
            co_ppm = max(0.2, (volts_co / 3.3) * 15.0)
        except Exception as e:
            print(f"[Sensor Error] Gas ADC read error: {e}")
    return round(co2_ppm, 1), round(co_ppm, 2)

def read_gps():
    lat = DEFAULT_LAT
    lng = DEFAULT_LNG
    if gps_serial:
        try:
            line = gps_serial.readline().decode('ascii', errors='replace')
            if line.startswith('$GPRMC') or line.startswith('$GPGGA'):
                msg = pynmea2.parse(line)
                if hasattr(msg, 'latitude') and hasattr(msg, 'longitude') and msg.latitude != 0:
                    lat = msg.latitude
                    lng = msg.longitude
        except Exception:
            pass
    return lat, lng

# ==========================================
# 4. MAIN TELEMETRY LOOP
# ==========================================
def main():
    print("=" * 60)
    print("  EcoPulse Raspberry Pi Environmental IoT Node")
    print(f"  Target Server: {BACKEND_URL}")
    print("=" * 60)

    while True:
        try:
            temp, hum = read_dht()
            co2, co = read_gas_sensors()
            lat, lng = read_gps()

            payload = {
                "co": co,
                "co2": co2,
                "pm25": 0.0,
                "temp": temp,
                "hum": hum,
                "latitude": lat,
                "longitude": lng
            }

            print(f"[Readings] CO2: {co2} ppm | CO: {co} ppm | Temp: {temp}°C | Hum: {hum}% | Lat: {lat:.4f}, Lng: {lng:.4f}")

            try:
                resp = requests.post(BACKEND_URL, json=payload, timeout=3.0)
                if resp.status_code == 200:
                    data = resp.json()
                    aqi = data.get("calculated_aqi", "--")
                    cat = data.get("category", "Unknown")
                    print(f"       -> [Sent OK] Calculated AQI: {aqi} ({cat})")
                else:
                    print(f"       -> [Server Error] HTTP {resp.status_code}")
            except requests.exceptions.RequestException as e:
                print(f"       -> [Network Error] Could not reach {BACKEND_URL}: {e}")

            time.sleep(TRANSMIT_INTERVAL)

        except KeyboardInterrupt:
            print("\n[Node] Terminated by user.")
            sys.exit(0)

if __name__ == "__main__":
    main()
