import psycopg2

try:
    conn = psycopg2.connect(
        dbname="neondb",
        user="neondb_owner",
        password="npg_xdRPS7mJas0M",
        host="ep-soft-brook-b30hvtau-pooler.c-4.ap-southeast-1.aws.neon.tech",
        hostaddr="3.0.27.201",
        port=5432,
        sslmode="require",
        connect_timeout=10
    )
    print("[SUCCESS] Connected to Neon PostgreSQL Cloud Database!")
    cur = conn.cursor()
    cur.execute("SELECT table_name FROM information_schema.tables WHERE table_schema='public';")
    tables = cur.fetchall()
    print("Tables found:", tables)
    
    cur.execute("SELECT COUNT(*) FROM readings;")
    count = cur.fetchone()[0]
    print(f"Total rows in 'readings': {count}")
    
    if count > 0:
        cur.execute("SELECT * FROM readings ORDER BY id DESC LIMIT 3;")
        for row in cur.fetchall():
            print("Row:", row)
    conn.close()
except Exception as e:
    print(f"[ERROR] {e}")
