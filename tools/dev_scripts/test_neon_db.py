import psycopg2
import time

NEON_DB_URL = "postgresql://neondb_owner:npg_xdRPS7mJas0M@ep-soft-brook-b30hvtau-pooler.c-4.ap-southeast-1.aws.neon.tech/neondb?sslmode=require"

print("[+] Testing Neon PostgreSQL Cloud Database Connection...")
start = time.time()
try:
    conn = psycopg2.connect(NEON_DB_URL, connect_timeout=10)
    cur = conn.cursor()
    cur.execute("SELECT version();")
    ver = cur.fetchone()[0]
    latency = int((time.time() - start) * 1000)
    print(f"[SUCCESS] Connected to Neon PostgreSQL!")
    print(f"    Version: {ver}")
    print(f"    Round-trip latency: {latency} ms")
    
    # Check readings count
    cur.execute("SELECT COUNT(*) FROM readings;")
    count = cur.fetchone()[0]
    print(f"    Readings count: {count}")
    
    # Check latest reading
    cur.execute("SELECT * FROM readings ORDER BY id DESC LIMIT 1;")
    latest = cur.fetchone()
    print(f"    Latest reading: {latest}")
    
    conn.close()
except Exception as e:
    print(f"[FAILED] Error connecting to Neon DB: {e}")
