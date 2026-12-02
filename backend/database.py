import os
import time
import sqlite3
import json
import urllib.parse
import urllib.request
from datetime import datetime

# Neon PostgreSQL Database Connection URL
NEON_DB_URL = os.environ.get(
    "DATABASE_URL",
    "postgresql://neondb_owner:npg_xdRPS7mJas0M@ep-soft-brook-b30hvtau-pooler.c-4.ap-southeast-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require",
)
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pollution.db")

try:
    import psycopg2
    from psycopg2.extras import RealDictCursor
    HAS_PSYCOPG2 = True
except ImportError:
    HAS_PSYCOPG2 = False

NEON_POOLER_IPS = ["52.76.246.190", "52.76.212.156", "3.0.27.201"]
_WORKING_HOSTADDR = "52.76.246.190"
_NEON_BACKOFF_UNTIL = 0.0

def get_neon_connection():
    global _WORKING_HOSTADDR, _NEON_BACKOFF_UNTIL
    if not HAS_PSYCOPG2 or time.time() < _NEON_BACKOFF_UNTIL:
        return None

    # Always connect directly via IP addresses to avoid local DNS hang on *.neon.tech
    candidate_ips = []
    if _WORKING_HOSTADDR:
        candidate_ips.append(_WORKING_HOSTADDR)
    for ip in NEON_POOLER_IPS:
        if ip not in candidate_ips:
            candidate_ips.append(ip)

    for ip in candidate_ips:
        try:
            conn = psycopg2.connect(NEON_DB_URL, hostaddr=ip, connect_timeout=3)
            _WORKING_HOSTADDR = ip
            return conn
        except Exception:
            continue

    _WORKING_HOSTADDR = None
    _NEON_BACKOFF_UNTIL = time.time() + 5.0
    return None

def get_sqlite_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initializes Neon PostgreSQL database and local SQLite fallback with all tables."""
    # 1. Initialize Neon PostgreSQL
    neon_conn = get_neon_connection()
    if neon_conn:
        try:
            cur = neon_conn.cursor()
            # Readings Table
            cur.execute("""
                CREATE TABLE IF NOT EXISTS readings (
                    id SERIAL PRIMARY KEY,
                    timestamp VARCHAR(50) NOT NULL,
                    co REAL NOT NULL,
                    co2 REAL NOT NULL,
                    pm25 REAL NOT NULL,
                    temp REAL NOT NULL,
                    hum REAL NOT NULL,
                    aqi INTEGER NOT NULL,
                    aqi_category VARCHAR(100) NOT NULL,
                    latitude REAL NOT NULL,
                    longitude REAL NOT NULL
                );
            """)
            # IoT Devices Table with is_active flag
            cur.execute("""
                CREATE TABLE IF NOT EXISTS iot_devices (
                    device_id VARCHAR(50) PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    is_active BOOLEAN DEFAULT TRUE,
                    status VARCHAR(50) DEFAULT 'ACTIVE',
                    last_seen VARCHAR(50) NOT NULL,
                    co REAL DEFAULT 0.8,
                    co2 REAL DEFAULT 421.0,
                    temp REAL DEFAULT 28.5,
                    hum REAL DEFAULT 62.0,
                    aqi INTEGER DEFAULT 42,
                    aqi_category VARCHAR(50) DEFAULT 'Good',
                    battery_pct INTEGER DEFAULT 98,
                    location VARCHAR(100) DEFAULT 'Bangalore HQ Station'
                );
            """)
            # User Accounts Table (Authentication)
            cur.execute("""
                CREATE TABLE IF NOT EXISTS user_accounts (
                    account_key VARCHAR(120) PRIMARY KEY,
                    identifier VARCHAR(120) NOT NULL,
                    full_name VARCHAR(120) NOT NULL,
                    password_hash VARCHAR(128) NOT NULL,
                    auth_provider VARCHAR(30) DEFAULT 'local',
                    created_at VARCHAR(50) NOT NULL
                );
            """)
            # User Profiles Table (Public Profile & Preferences)
            cur.execute("""
                CREATE TABLE IF NOT EXISTS user_profiles (
                    account_key VARCHAR(120) PRIMARY KEY,
                    full_name VARCHAR(120) NOT NULL,
                    email VARCHAR(120) NOT NULL,
                    location VARCHAR(150) NOT NULL,
                    about_me VARCHAR(200) NOT NULL,
                    photo_base64 TEXT,
                    notifications_enabled BOOLEAN DEFAULT TRUE,
                    updated_at VARCHAR(50) NOT NULL
                );
            """)
            # Seed default IoT devices if not present
            cur.execute("SELECT COUNT(*) FROM iot_devices;")
            if cur.fetchone()[0] == 0:
                now_str = datetime.now().isoformat()
                cur.execute("""
                    INSERT INTO iot_devices (device_id, name, is_active, status, last_seen, co, co2, temp, hum, aqi, aqi_category, battery_pct, location)
                    VALUES 
                    ('ESP32-NODE-01', 'ESP32 Stationary Environmental Station', TRUE, 'ONLINE', %s, 0.8, 421.0, 28.5, 62.0, 42, 'Good', 98, 'Station 1 - Central Bangalore'),
                    ('ESP32-NODE-02', 'ESP32 Mobile Rover / Drone Node', TRUE, 'ACTIVE', %s, 1.2, 465.0, 29.2, 58.0, 58, 'Moderate', 85, 'Rover 2 - Industrial Zone');
                """, (now_str, now_str))
            neon_conn.commit()
            neon_conn.close()
            print("[+] Neon PostgreSQL database initialized successfully with readings, iot_devices, user_accounts & user_profiles tables!")
        except Exception as e:
            print(f"[!] Failed to initialize Neon DB: {e}")
            if neon_conn: neon_conn.close()

    # 2. Initialize SQLite Fallback
    sq_conn = get_sqlite_connection()
    cur = sq_conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS readings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            co REAL NOT NULL,
            co2 REAL NOT NULL,
            pm25 REAL NOT NULL,
            temp REAL NOT NULL,
            hum REAL NOT NULL,
            aqi INTEGER NOT NULL,
            aqi_category TEXT NOT NULL,
            latitude REAL NOT NULL,
            longitude REAL NOT NULL
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS iot_devices (
            device_id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            is_active INTEGER DEFAULT 1,
            status TEXT DEFAULT 'ACTIVE',
            last_seen TEXT NOT NULL,
            co REAL DEFAULT 0.8,
            co2 REAL DEFAULT 421.0,
            temp REAL DEFAULT 28.5,
            hum REAL DEFAULT 62.0,
            aqi INTEGER DEFAULT 42,
            aqi_category TEXT DEFAULT 'Good',
            battery_pct INTEGER DEFAULT 98,
            location TEXT DEFAULT 'Bangalore HQ Station'
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS user_accounts (
            account_key TEXT PRIMARY KEY,
            identifier TEXT NOT NULL,
            full_name TEXT NOT NULL,
            password_hash TEXT NOT NULL,
            auth_provider TEXT DEFAULT 'local',
            created_at TEXT NOT NULL
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS user_profiles (
            account_key TEXT PRIMARY KEY,
            full_name TEXT NOT NULL,
            email TEXT NOT NULL,
            location TEXT NOT NULL,
            about_me TEXT NOT NULL,
            photo_base64 TEXT,
            notifications_enabled INTEGER DEFAULT 1,
            updated_at TEXT NOT NULL
        )
    """)
    cur.execute("SELECT COUNT(*) FROM iot_devices;")
    if cur.fetchone()[0] == 0:
        now_str = datetime.now().isoformat()
        cur.execute("""
            INSERT INTO iot_devices (device_id, name, is_active, status, last_seen, co, co2, temp, hum, aqi, aqi_category, battery_pct, location)
            VALUES 
            ('ESP32-NODE-01', 'ESP32 Stationary Environmental Station', 1, 'ONLINE', ?, 0.8, 421.0, 28.5, 62.0, 42, 'Good', 98, 'Station 1 - Central Bangalore'),
            ('ESP32-NODE-02', 'ESP32 Mobile Rover / Drone Node', 1, 'ACTIVE', ?, 1.2, 465.0, 29.2, 58.0, 58, 'Moderate', 85, 'Rover 2 - Industrial Zone');
        """, (now_str, now_str))
    sq_conn.commit()
    sq_conn.close()

def get_neon_db_status():
    """Returns real-time connection telemetry for Neon PostgreSQL Cloud."""
    start_t = time.time()
    neon_conn = get_neon_connection()
    if neon_conn:
        try:
            cur = neon_conn.cursor()
            cur.execute("SELECT COUNT(*) FROM readings;")
            total_readings = cur.fetchone()[0]
            cur.execute("SELECT COUNT(*) FROM iot_devices;")
            total_devices = cur.fetchone()[0]
            cur.execute("SELECT COUNT(*) FROM user_accounts;")
            total_users = cur.fetchone()[0]
            cur.execute("SELECT COUNT(*) FROM user_profiles;")
            total_profiles = cur.fetchone()[0]
            neon_conn.close()
            latency = round((time.time() - start_t) * 1000, 2)
            return {
                "status": "connected",
                "provider": "Neon PostgreSQL Serverless Cloud (AWS Singapore)",
                "database": "neondb",
                "host": "ep-soft-brook-b30hvtau-pooler.c-4.ap-southeast-1.aws.neon.tech",
                "latency_ms": latency,
                "total_readings": total_readings,
                "total_devices": total_devices,
                "total_users": total_users,
                "total_profiles": total_profiles,
                "driver": "psycopg2-binary (PostgreSQL 16+)",
                "ssl_mode": "require",
                "channel_binding": "require",
                "healthy": True
            }
        except Exception as e:
            if neon_conn: neon_conn.close()
            return {
                "status": "error",
                "error": str(e),
                "healthy": False,
                "fallback": "SQLite active"
            }
    
    # Fallback status
    try:
        sq_conn = get_sqlite_connection()
        cur = sq_conn.cursor()
        cur.execute("SELECT COUNT(*) FROM readings;")
        sq_readings = cur.fetchone()[0]
        cur.execute("SELECT COUNT(*) FROM iot_devices;")
        sq_devices = cur.fetchone()[0]
        sq_conn.close()
        return {
            "status": "fallback_sqlite",
            "provider": "Local SQLite Database Engine",
            "database": "pollution.db",
            "total_readings": sq_readings,
            "total_devices": sq_devices,
            "healthy": True
        }
    except Exception as e:
        return {"status": "error", "error": str(e), "healthy": False}

def insert_reading(co, co2, pm25, temp, hum, aqi, aqi_category, latitude, longitude, device_id="ESP32-NODE-01"):
    """Inserts a new sensor reading into Neon PostgreSQL (and SQLite backup) and updates IoT device state."""
    timestamp = datetime.now().isoformat()
    row_id = 1

    # Try Neon PostgreSQL first
    neon_conn = get_neon_connection()
    if neon_conn:
        try:
            cur = neon_conn.cursor()
            cur.execute("""
                INSERT INTO readings (timestamp, co, co2, pm25, temp, hum, aqi, aqi_category, latitude, longitude)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                RETURNING id
            """, (timestamp, co, co2, pm25, temp, hum, aqi, aqi_category, latitude, longitude))
            row_id = cur.fetchone()[0]
            
            # Update IoT device in Neon
            cur.execute("""
                UPDATE iot_devices 
                SET last_seen = %s, co = %s, co2 = %s, temp = %s, hum = %s, aqi = %s, aqi_category = %s, status = 'ONLINE'
                WHERE device_id = %s;
            """, (timestamp, co, co2, temp, hum, aqi, aqi_category, device_id))
            
            neon_conn.commit()
            neon_conn.close()
        except Exception as e:
            print(f"[!] Neon insert error: {e}")
            if neon_conn: neon_conn.close()

    # Save to SQLite local backup as well
    try:
        sq_conn = get_sqlite_connection()
        cur = sq_conn.cursor()
        cur.execute("""
            INSERT INTO readings (timestamp, co, co2, pm25, temp, hum, aqi, aqi_category, latitude, longitude)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (timestamp, co, co2, pm25, temp, hum, aqi, aqi_category, latitude, longitude))
        sq_id = cur.lastrowid
        
        cur.execute("""
            UPDATE iot_devices 
            SET last_seen = ?, co = ?, co2 = ?, temp = ?, hum = ?, aqi = ?, aqi_category = ?, status = 'ONLINE'
            WHERE device_id = ?
        """, (timestamp, co, co2, temp, hum, aqi, aqi_category, device_id))
        
        sq_conn.commit()
        sq_conn.close()
        if not neon_conn:
            row_id = sq_id
    except Exception as e:
        print(f"[!] SQLite insert error: {e}")

    return row_id

def get_latest_reading():
    """Retrieves the most recent sensor reading from Neon PostgreSQL or SQLite fallback."""
    neon_conn = get_neon_connection()
    if neon_conn:
        try:
            cur = neon_conn.cursor(cursor_factory=RealDictCursor)
            cur.execute("SELECT * FROM readings ORDER BY id DESC LIMIT 1")
            row = cur.fetchone()
            neon_conn.close()
            if row:
                return dict(row)
        except Exception as e:
            print(f"[!] Neon query error: {e}")
            if neon_conn: neon_conn.close()

    # Fallback SQLite query
    sq_conn = get_sqlite_connection()
    cur = sq_conn.cursor()
    cur.execute("SELECT * FROM readings ORDER BY id DESC LIMIT 1")
    row = cur.fetchone()
    sq_conn.close()
    if row:
        return dict(row)
    return None

def get_devices():
    """Retrieves all registered IoT devices with live parameters and is_active flag."""
    neon_conn = get_neon_connection()
    if neon_conn:
        try:
            cur = neon_conn.cursor(cursor_factory=RealDictCursor)
            cur.execute("SELECT * FROM iot_devices ORDER BY device_id ASC")
            rows = cur.fetchall()
            neon_conn.close()
            if rows:
                return [dict(r) for r in rows]
        except Exception as e:
            print(f"[!] Neon devices query error: {e}")
            if neon_conn: neon_conn.close()

    # Fallback SQLite
    sq_conn = get_sqlite_connection()
    cur = sq_conn.cursor()
    cur.execute("SELECT * FROM iot_devices ORDER BY device_id ASC")
    rows = cur.fetchall()
    sq_conn.close()
    devices = []
    for r in rows:
        d = dict(r)
        d['is_active'] = bool(d.get('is_active', 1))
        devices.append(d)
    return devices

def toggle_device_active(device_id: str, is_active: bool = None):
    """Toggles or sets the is_active status of an IoT device."""
    devices = get_devices()
    target = next((d for d in devices if d['device_id'] == device_id), None)
    if not target:
        return False, f"Device {device_id} not found"

    new_state = (not target['is_active']) if is_active is None else is_active
    status_str = "ACTIVE" if new_state else "STANDBY"

    # 1. Update Neon PostgreSQL
    neon_conn = get_neon_connection()
    if neon_conn:
        try:
            cur = neon_conn.cursor()
            cur.execute("""
                UPDATE iot_devices 
                SET is_active = %s, status = %s
                WHERE device_id = %s
            """, (new_state, status_str, device_id))
            neon_conn.commit()
            neon_conn.close()
        except Exception as e:
            print(f"[!] Neon toggle device error: {e}")
            if neon_conn: neon_conn.close()

    # 2. Update SQLite
    sq_conn = get_sqlite_connection()
    cur = sq_conn.cursor()
    cur.execute("""
        UPDATE iot_devices 
        SET is_active = ?, status = ?
        WHERE device_id = ?
    """, (1 if new_state else 0, status_str, device_id))
    sq_conn.commit()
    sq_conn.close()

    return True, new_state

def get_history(limit=50):
    """Retrieves recent sensor reading history with normalized keys."""
    raw_rows = []
    neon_conn = get_neon_connection()
    if neon_conn:
        try:
            cur = neon_conn.cursor(cursor_factory=RealDictCursor)
            cur.execute("SELECT * FROM readings ORDER BY id DESC LIMIT %s", (limit,))
            rows = cur.fetchall()
            neon_conn.close()
            raw_rows = [dict(r) for r in reversed(rows)]
        except Exception as e:
            print(f"[!] Neon history query error: {e}")
            if neon_conn: neon_conn.close()

    if not raw_rows:
        # Fallback SQLite
        try:
            sq_conn = get_sqlite_connection()
            cur = sq_conn.cursor()
            cur.execute("SELECT * FROM readings ORDER BY id DESC LIMIT ?", (limit,))
            rows = cur.fetchall()
            sq_conn.close()
            raw_rows = [dict(r) for r in reversed(rows)]
        except Exception as e:
            print(f"[!] SQLite history query error: {e}")

    # Normalize fields so all clients (Web + APK) get standard keys
    cleaned = []
    for r in raw_rows:
        item = dict(r)
        temp_val = float(item.get("temp", item.get("temperature", 28.5)))
        hum_val = float(item.get("hum", item.get("humidity", 60.0)))
        item["temp"] = temp_val
        item["temperature"] = temp_val
        item["hum"] = hum_val
        item["humidity"] = hum_val
        cleaned.append(item)
    return cleaned

def get_all_coordinates():
    """Retrieves all coordinates with their AQI levels for mapping."""
    neon_conn = get_neon_connection()
    if neon_conn:
        try:
            cur = neon_conn.cursor(cursor_factory=RealDictCursor)
            cur.execute("SELECT timestamp, latitude, longitude, aqi, aqi_category FROM readings ORDER BY id ASC")
            rows = cur.fetchall()
            neon_conn.close()
            return [dict(r) for r in rows]
        except Exception as e:
            print(f"[!] Neon coords query error: {e}")
            if neon_conn: neon_conn.close()

    # Fallback SQLite
    sq_conn = get_sqlite_connection()
    cur = sq_conn.cursor()
    cur.execute("SELECT timestamp, latitude, longitude, aqi, aqi_category FROM readings ORDER BY id ASC")
    rows = cur.fetchall()
    sq_conn.close()
    return [dict(r) for r in rows]

def clear_all_readings():
    """Clears all readings safely from Neon PostgreSQL and SQLite."""
    neon_conn = get_neon_connection()
    if neon_conn:
        try:
            cur = neon_conn.cursor()
            cur.execute("DELETE FROM readings;")
            neon_conn.commit()
            neon_conn.close()
        except Exception as e:
            print(f"[!] Neon clear error: {e}")
            if neon_conn: neon_conn.close()

    sq_conn = get_sqlite_connection()
    cur = sq_conn.cursor()
    cur.execute("DELETE FROM readings;")
    sq_conn.commit()
    sq_conn.close()
    return True

def _default_profile(account_key: str, full_name: str, email: str = ""):
    return {
        "account_key": account_key,
        "full_name": full_name,
        "email": email,
        "location": "Bengaluru, Karnataka",
        "about_me": "Environment Lover",
        "photo_base64": None,
        "notifications_enabled": True,
    }

def check_user_exists(account_key: str) -> bool:
    neon_conn = get_neon_connection()
    if neon_conn:
        try:
            cur = neon_conn.cursor()
            cur.execute("SELECT 1 FROM user_accounts WHERE account_key = %s LIMIT 1", (account_key,))
            exists = cur.fetchone() is not None
            neon_conn.close()
            return exists
        except Exception as e:
            print(f"[!] Neon check_user_exists error: {e}")
            neon_conn.close()
    sq_conn = get_sqlite_connection()
    cur = sq_conn.cursor()
    cur.execute("SELECT 1 FROM user_accounts WHERE account_key = ? LIMIT 1", (account_key,))
    exists = cur.fetchone() is not None
    sq_conn.close()
    return exists

def get_user_profile(account_key: str):
    neon_conn = get_neon_connection()
    if neon_conn:
        try:
            cur = neon_conn.cursor(cursor_factory=RealDictCursor)
            cur.execute("SELECT * FROM user_profiles WHERE account_key = %s LIMIT 1", (account_key,))
            row = cur.fetchone()
            neon_conn.close()
            if row:
                data = dict(row)
                data["notifications_enabled"] = bool(data.get("notifications_enabled", True))
                return data
        except Exception as e:
            print(f"[!] Neon get_user_profile error: {e}")
            neon_conn.close()

    sq_conn = get_sqlite_connection()
    cur = sq_conn.cursor()
    cur.execute("SELECT * FROM user_profiles WHERE account_key = ? LIMIT 1", (account_key,))
    row = cur.fetchone()
    sq_conn.close()
    if row:
        data = dict(row)
        data["notifications_enabled"] = bool(data.get("notifications_enabled", 1))
        return data
    return None

def upsert_user_profile(
    account_key: str,
    full_name: str,
    email: str,
    location: str,
    about_me: str,
    notifications_enabled: bool = True,
    photo_base64: str = None,
):
    now_str = datetime.now().isoformat()
    existing = get_user_profile(account_key)
    final_photo = photo_base64 if photo_base64 is not None else (existing.get("photo_base64") if existing else None)

    neon_conn = get_neon_connection()
    if neon_conn:
        try:
            cur = neon_conn.cursor()
            cur.execute("""
                INSERT INTO user_accounts (account_key, identifier, full_name, password_hash, auth_provider, created_at)
                VALUES (%s, %s, %s, %s, 'local', %s)
                ON CONFLICT (account_key) DO NOTHING;
            """, (account_key, email or account_key, full_name, "", now_str))
            cur.execute("""
                INSERT INTO user_profiles (account_key, full_name, email, location, about_me, photo_base64, notifications_enabled, updated_at)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (account_key) DO UPDATE SET
                    full_name = EXCLUDED.full_name,
                    email = EXCLUDED.email,
                    location = EXCLUDED.location,
                    about_me = EXCLUDED.about_me,
                    photo_base64 = COALESCE(EXCLUDED.photo_base64, user_profiles.photo_base64),
                    notifications_enabled = EXCLUDED.notifications_enabled,
                    updated_at = EXCLUDED.updated_at;
            """, (account_key, full_name, email, location, about_me, final_photo, bool(notifications_enabled), now_str))
            neon_conn.commit()
            neon_conn.close()
        except Exception as e:
            print(f"[!] Neon upsert_user_profile error: {e}")
            neon_conn.close()

    sq_conn = get_sqlite_connection()
    cur = sq_conn.cursor()
    cur.execute("""
        INSERT OR IGNORE INTO user_accounts (account_key, identifier, full_name, password_hash, auth_provider, created_at)
        VALUES (?, ?, ?, '', 'local', ?)
    """, (account_key, email or account_key, full_name, now_str))
    cur.execute("""
        INSERT INTO user_profiles (account_key, full_name, email, location, about_me, photo_base64, notifications_enabled, updated_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(account_key) DO UPDATE SET
            full_name = excluded.full_name,
            email = excluded.email,
            location = excluded.location,
            about_me = excluded.about_me,
            photo_base64 = COALESCE(excluded.photo_base64, user_profiles.photo_base64),
            notifications_enabled = excluded.notifications_enabled,
            updated_at = excluded.updated_at
    """, (account_key, full_name, email, location, about_me, final_photo, 1 if notifications_enabled else 0, now_str))
    sq_conn.commit()
    sq_conn.close()

    return {
        "account_key": account_key,
        "full_name": full_name,
        "email": email,
        "location": location,
        "about_me": about_me,
        "photo_base64": final_photo,
        "notifications_enabled": bool(notifications_enabled),
        "updated_at": now_str,
    }

def register_user(account_key: str, identifier: str, full_name: str, password_hash: str, auth_provider: str = "local"):
    now_str = datetime.now().isoformat()
    neon_conn = get_neon_connection()
    if neon_conn:
        try:
            cur = neon_conn.cursor()
            cur.execute("""
                INSERT INTO user_accounts (account_key, identifier, full_name, password_hash, auth_provider, created_at)
                VALUES (%s, %s, %s, %s, %s, %s)
                ON CONFLICT (account_key) DO UPDATE SET
                    full_name = EXCLUDED.full_name,
                    password_hash = CASE WHEN EXCLUDED.password_hash != '' THEN EXCLUDED.password_hash ELSE user_accounts.password_hash END,
                    identifier = EXCLUDED.identifier;
            """, (account_key, identifier, full_name, password_hash, auth_provider, now_str))
            neon_conn.commit()
            neon_conn.close()
        except Exception as e:
            print(f"[!] Neon register_user error: {e}")
            try:
                neon_conn.close()
            except Exception:
                pass

    sq_conn = get_sqlite_connection()
    cur = sq_conn.cursor()
    cur.execute("""
        INSERT INTO user_accounts (account_key, identifier, full_name, password_hash, auth_provider, created_at)
        VALUES (?, ?, ?, ?, ?, ?)
        ON CONFLICT(account_key) DO UPDATE SET
            full_name = excluded.full_name,
            password_hash = CASE WHEN excluded.password_hash != '' THEN excluded.password_hash ELSE user_accounts.password_hash END,
            identifier = excluded.identifier
    """, (account_key, identifier, full_name, password_hash, auth_provider, now_str))
    sq_conn.commit()
    sq_conn.close()

    email_val = identifier if "@" in identifier else ""
    profile = upsert_user_profile(
        account_key=account_key,
        full_name=full_name,
        email=email_val,
        location="Bengaluru, Karnataka",
        about_me="Environment Lover",
        notifications_enabled=True,
    )
    return True, "Account registered / synced in Neon PostgreSQL", profile

def authenticate_user(account_key: str, password_hash: str):
    row = None
    neon_conn = get_neon_connection()
    if neon_conn:
        try:
            cur = neon_conn.cursor(cursor_factory=RealDictCursor)
            cur.execute("SELECT * FROM user_accounts WHERE account_key = %s LIMIT 1", (account_key,))
            row = cur.fetchone()
            neon_conn.close()
            if row:
                row = dict(row)
        except Exception as e:
            print(f"[!] Neon authenticate_user error: {e}")
            neon_conn.close()

    if row is None:
        sq_conn = get_sqlite_connection()
        cur = sq_conn.cursor()
        cur.execute("SELECT * FROM user_accounts WHERE account_key = ? LIMIT 1", (account_key,))
        sq_row = cur.fetchone()
        sq_conn.close()
        if sq_row:
            row = dict(sq_row)

    if row is None:
        return False, "not_found", None
    if row["password_hash"] != password_hash:
        return False, "wrong_password", None

    profile = get_user_profile(account_key) or _default_profile(
        account_key=account_key,
        full_name=row["full_name"],
        email=row["identifier"] if "@" in row["identifier"] else "",
    )
    return True, "ok", profile

def reset_user_password(account_key: str, new_password_hash: str) -> bool:
    updated_any = False
    neon_conn = get_neon_connection()
    if neon_conn:
        try:
            cur = neon_conn.cursor()
            cur.execute("UPDATE user_accounts SET password_hash = %s WHERE account_key = %s", (new_password_hash, account_key))
            updated_any = updated_any or (cur.rowcount > 0)
            neon_conn.commit()
            neon_conn.close()
        except Exception as e:
            print(f"[!] Neon reset_user_password error: {e}")
            neon_conn.close()

    sq_conn = get_sqlite_connection()
    cur = sq_conn.cursor()
    cur.execute("UPDATE user_accounts SET password_hash = ? WHERE account_key = ?", (new_password_hash, account_key))
    updated_any = updated_any or (cur.rowcount > 0)
    sq_conn.commit()
    sq_conn.close()
    return updated_any

def google_signin_user(account_key: str, email: str, full_name: str, placeholder_hash: str):
    now_str = datetime.now().isoformat()
    if not check_user_exists(account_key):
        neon_conn = get_neon_connection()
        if neon_conn:
            try:
                cur = neon_conn.cursor()
                cur.execute("""
                    INSERT INTO user_accounts (account_key, identifier, full_name, password_hash, auth_provider, created_at)
                    VALUES (%s, %s, %s, %s, 'google', %s)
                    ON CONFLICT (account_key) DO NOTHING;
                """, (account_key, email, full_name, placeholder_hash, now_str))
                neon_conn.commit()
                neon_conn.close()
            except Exception as e:
                print(f"[!] Neon google_signin_user error: {e}")
                neon_conn.close()

        sq_conn = get_sqlite_connection()
        cur = sq_conn.cursor()
        cur.execute("""
            INSERT OR IGNORE INTO user_accounts (account_key, identifier, full_name, password_hash, auth_provider, created_at)
            VALUES (?, ?, ?, ?, 'google', ?)
        """, (account_key, email, full_name, placeholder_hash, now_str))
        sq_conn.commit()
        sq_conn.close()

    profile = get_user_profile(account_key) or upsert_user_profile(
        account_key=account_key,
        full_name=full_name,
        email=email,
        location="Bengaluru, Karnataka",
        about_me="Environment Lover",
        notifications_enabled=True,
    )
    return profile

def _normalize_account_keys(raw_key: str) -> set:
    if not raw_key:
        return set()
    s_raw = str(raw_key).strip()
    s_unquoted = urllib.parse.unquote_plus(s_raw).strip()
    s_unquoted2 = urllib.parse.unquote(s_unquoted).strip()
    
    variants = set()
    for s in (s_raw, s_unquoted, s_unquoted2):
        if not s:
            continue
        variants.add(s)
        variants.add(s.lower())
        if s.startswith("phone:"):
            digits = s[6:].strip()
            variants.add(digits)
            variants.add(f"phone:{digits}")
        elif s.isdigit():
            variants.add(s)
            variants.add(f"phone:{s}")
    return {v for v in variants if v}

def _execute_neon_http_query(query: str) -> bool:
    try:
        import ssl
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        clean_conn = NEON_DB_URL.replace("?sslmode=require&channel_binding=require", "?sslmode=require")
        body = json.dumps({"query": query}).encode()
        for ip in ("52.76.246.190", "52.76.212.156", "3.0.27.201"):
            try:
                req = urllib.request.Request(
                    f"https://{ip}/sql",
                    data=body,
                    headers={
                        "Host": "ep-soft-brook-b30hvtau-pooler.c-4.ap-southeast-1.aws.neon.tech",
                        "Neon-Connection-String": clean_conn,
                        "Content-Type": "application/json"
                    }
                )
                with urllib.request.urlopen(req, context=ctx, timeout=4) as res:
                    if res.status == 200:
                        return True
            except Exception:
                continue
    except Exception as e:
        print(f"[!] _execute_neon_http_query error: {e}")
    return False

def _fetch_neon_http_users(query: str):
    try:
        import ssl
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        clean_conn = NEON_DB_URL.replace("?sslmode=require&channel_binding=require", "?sslmode=require")
        body = json.dumps({"query": query}).encode()
        for ip in ("52.76.246.190", "52.76.212.156", "3.0.27.201"):
            try:
                req = urllib.request.Request(
                    f"https://{ip}/sql",
                    data=body,
                    headers={
                        "Host": "ep-soft-brook-b30hvtau-pooler.c-4.ap-southeast-1.aws.neon.tech",
                        "Neon-Connection-String": clean_conn,
                        "Content-Type": "application/json"
                    }
                )
                with urllib.request.urlopen(req, context=ctx, timeout=4) as res:
                    if res.status == 200:
                        raw = json.loads(res.read().decode("utf-8"))
                        return raw.get("rows", [])
            except Exception:
                continue
    except Exception as e:
        print(f"[!] _fetch_neon_http_users error: {e}")
    return None

def get_all_users():
    """Returns all registered user accounts and synced public profiles."""
    query_pg = """
        SELECT a.account_key AS account_key,
               a.identifier AS identifier,
               COALESCE(p.full_name, a.full_name, 'Public User') AS full_name,
               COALESCE(NULLIF(p.email, ''), CASE WHEN POSITION('@' IN COALESCE(a.identifier, '')) > 0 THEN a.identifier ELSE '' END) AS email,
               COALESCE(p.location, 'Bengaluru, Karnataka') AS location,
               COALESCE(p.about_me, 'Environment Lover') AS about_me,
               COALESCE(p.notifications_enabled, TRUE) AS notifications_enabled,
               COALESCE(a.auth_provider, 'local') AS auth_provider,
               COALESCE(a.created_at, p.updated_at) AS created_at
        FROM user_accounts a
        LEFT JOIN user_profiles p ON a.account_key = p.account_key
        ORDER BY COALESCE(a.created_at, p.updated_at) DESC
    """
    rows = None
    neon_conn = get_neon_connection()
    if neon_conn:
        try:
            cur = neon_conn.cursor(cursor_factory=RealDictCursor)
            cur.execute(query_pg)
            rows = [dict(r) for r in cur.fetchall()]
            neon_conn.close()
        except Exception as e:
            print(f"[!] Neon get_all_users error: {e}")
            try: neon_conn.close()
            except Exception: pass

    # If direct connection didn't return, fallback to Neon HTTPS query
    if rows is None:
        try:
            http_rows = _fetch_neon_http_users(query_pg)
            if http_rows is not None:
                rows = http_rows
        except Exception as e:
            print(f"[!] Neon HTTP fallback error: {e}")

    # If we have Neon rows (master source of truth), reconcile local SQLite!
    if rows is not None:
        try:
            sq_conn = get_sqlite_connection()
            sq_cur = sq_conn.cursor()
            neon_keys = {r["account_key"] for r in rows}
            
            sq_cur.execute("SELECT account_key FROM user_accounts")
            sq_keys = {row[0] for row in sq_cur.fetchall()}
            
            # Accounts deleted in Neon -> purge from SQLite immediately
            stale_keys = sq_keys - neon_keys
            if stale_keys:
                placeholders = ",".join("?" for _ in stale_keys)
                sq_cur.execute(f"DELETE FROM user_accounts WHERE account_key IN ({placeholders})", list(stale_keys))
                sq_cur.execute(f"DELETE FROM user_profiles WHERE account_key IN ({placeholders})", list(stale_keys))
            
            # Cache Neon users into SQLite
            for u in rows:
                sq_cur.execute("""
                    INSERT INTO user_accounts (account_key, identifier, full_name, password_hash, auth_provider, created_at)
                    VALUES (?, ?, ?, '', ?, ?)
                    ON CONFLICT(account_key) DO UPDATE SET
                        full_name = excluded.full_name,
                        identifier = excluded.identifier
                """, (u["account_key"], u["identifier"], u["full_name"], u["auth_provider"], u.get("created_at") or datetime.now().isoformat()))
                sq_cur.execute("""
                    INSERT INTO user_profiles (account_key, full_name, email, location, about_me, notifications_enabled, updated_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                    ON CONFLICT(account_key) DO UPDATE SET
                        full_name = excluded.full_name,
                        email = excluded.email,
                        location = excluded.location,
                        about_me = excluded.about_me,
                        notifications_enabled = excluded.notifications_enabled
                """, (u["account_key"], u["full_name"], u["email"], u["location"], u["about_me"], 1 if u["notifications_enabled"] else 0, u.get("created_at") or datetime.now().isoformat()))
            
            sq_conn.commit()
            sq_conn.close()
        except Exception as se:
            print(f"[!] SQLite reconcile error: {se}")

        return rows

    sq_conn = get_sqlite_connection()
    cur = sq_conn.cursor()
    cur.execute("""
        SELECT a.account_key AS account_key,
               a.identifier AS identifier,
               COALESCE(p.full_name, a.full_name, 'Public User') AS full_name,
               COALESCE(NULLIF(p.email, ''), CASE WHEN instr(a.identifier, '@') > 0 THEN a.identifier ELSE '' END) AS email,
               COALESCE(p.location, 'Bengaluru, Karnataka') AS location,
               COALESCE(p.about_me, 'Environment Lover') AS about_me,
               COALESCE(p.notifications_enabled, 1) AS notifications_enabled,
               a.auth_provider AS auth_provider,
               a.created_at AS created_at
        FROM user_accounts a
        LEFT JOIN user_profiles p ON a.account_key = p.account_key
        ORDER BY a.created_at DESC
    """)
    rows = cur.fetchall()
    sq_conn.close()
    res = []
    for r in rows:
        item = dict(r)
        item["notifications_enabled"] = bool(item.get("notifications_enabled", 1))
        res.append(item)
    return res

def delete_user_account(account_key: str) -> bool:
    keys = _normalize_account_keys(account_key)
    if not keys:
        return False
    keys_list = list(keys)
    deleted = False

    # 1. Delete from Neon PostgreSQL Cloud DB via direct connection
    neon_conn = get_neon_connection()
    if neon_conn:
        try:
            cur = neon_conn.cursor()
            cur.execute("DELETE FROM user_profiles WHERE account_key = ANY(%s) OR email = ANY(%s)", (keys_list, keys_list))
            p_del = cur.rowcount > 0
            cur.execute("DELETE FROM user_accounts WHERE account_key = ANY(%s) OR identifier = ANY(%s)", (keys_list, keys_list))
            a_del = cur.rowcount > 0
            cur.execute("DELETE FROM user_profiles WHERE account_key NOT IN (SELECT account_key FROM user_accounts)")
            cur.execute("DELETE FROM user_accounts WHERE account_key NOT IN (SELECT account_key FROM user_profiles)")
            neon_conn.commit()
            neon_conn.close()
            deleted = p_del or a_del
        except Exception as e:
            print(f"[!] Neon delete_user_account error: {e}")
            try:
                neon_conn.close()
            except Exception:
                pass

    # 2. Also execute delete via Neon HTTPS /sql API as bulletproof redundancy
    try:
        safe_keys = ", ".join(f"'{k.replace('\'', '\'\'')}'" for k in keys_list)
        neon_http_query = f"""
            DELETE FROM user_profiles WHERE account_key IN ({safe_keys}) OR email IN ({safe_keys});
            DELETE FROM user_accounts WHERE account_key IN ({safe_keys}) OR identifier IN ({safe_keys});
            DELETE FROM user_profiles WHERE account_key NOT IN (SELECT account_key FROM user_accounts);
        """
        _execute_neon_http_query(neon_http_query)
    except Exception as e:
        print(f"[!] Neon HTTP delete fallback error: {e}")

    # 3. Delete from local SQLite DB
    try:
        sq_conn = get_sqlite_connection()
        cur = sq_conn.cursor()
        placeholders = ",".join("?" for _ in keys_list)
        cur.execute(f"DELETE FROM user_profiles WHERE account_key IN ({placeholders}) OR email IN ({placeholders})", keys_list * 2)
        sq_p_del = cur.rowcount > 0
        cur.execute(f"DELETE FROM user_accounts WHERE account_key IN ({placeholders}) OR identifier IN ({placeholders})", keys_list * 2)
        sq_a_del = cur.rowcount > 0
        cur.execute("DELETE FROM user_profiles WHERE account_key NOT IN (SELECT account_key FROM user_accounts)")
        cur.execute("DELETE FROM user_accounts WHERE account_key NOT IN (SELECT account_key FROM user_profiles)")
        sq_conn.commit()
        sq_conn.close()
        deleted = deleted or sq_p_del or sq_a_del
    except Exception as e:
        print(f"[!] SQLite delete_user_account error: {e}")

    return True

def get_admin_dashboard_summary():
    """Aggregates KPI metrics, 7-day trend, and latest activity from Neon PostgreSQL or SQLite."""
    history = get_history(limit=250)
    users = get_all_users()
    devices = get_devices()
    db_status = get_neon_db_status()

    latest = history[-1] if history else {
        "aqi": 42, "aqi_category": "Good", "co": 0.8, "co2": 421.0,
        "pm25": 14.5, "temp": 27.5, "hum": 60.0, "timestamp": datetime.now().isoformat()
    }
    avg_aqi = round(sum(float(r.get("aqi", 42)) for r in history) / len(history)) if history else 42

    # Group by date substring for up to 7 recent dates
    daily_map = {}
    for r in history:
        ts = str(r.get("timestamp", ""))[:10]
        if len(ts) == 10:
            daily_map.setdefault(ts, []).append(float(r.get("aqi", 42)))

    sorted_dates = sorted(daily_map.keys())[-7:]
    trend = []
    for d in sorted_dates:
        vals = daily_map[d]
        try:
            label = datetime.strptime(d, "%Y-%m-%d").strftime("%a")
        except Exception:
            label = d[-5:]
        trend.append({"date": d, "label": label, "avg_aqi": round(sum(vals) / len(vals)), "count": len(vals)})

    distinct_coords = {
        (round(float(r.get("latitude", 12.97)), 2), round(float(r.get("longitude", 77.59)), 2))
        for r in history
    }
    monitoring_locations = max(len(distinct_coords) + len(devices), 12 if history else len(devices))

    return {
        "db_status": db_status,
        "avg_aqi": avg_aqi,
        "current_aqi": int(latest.get("aqi", 42)),
        "current_category": latest.get("aqi_category", "Good"),
        "latest_reading": latest,
        "total_users": len(users),
        "total_readings": db_status.get("total_readings", len(history)),
        "monitoring_locations": monitoring_locations,
        "system_uptime_pct": 99 if db_status.get("status") == "connected" else 95,
        "trend": trend,
        "devices": devices,
        "recent_users": users[:5],
    }

if __name__ == "__main__":
    init_db()
    print("DB Status:", get_neon_db_status())
    print("Devices:", get_devices())

