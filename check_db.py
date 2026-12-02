import sys, os
sys.path.append(r"c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\backend")
from database import get_neon_connection, get_sqlite_connection

print("=== CHECKING NEON POSTGRESQL ===")
nconn = get_neon_connection()
if nconn:
    cur = nconn.cursor()
    cur.execute("SELECT account_key, identifier, full_name, created_at FROM user_accounts;")
    print("Neon user_accounts:", cur.fetchall())
    cur.execute("SELECT account_key, full_name, email, location FROM user_profiles;")
    print("Neon user_profiles:", cur.fetchall())
    nconn.close()
else:
    print("Neon connection failed!")

print("\n=== CHECKING SQLITE ===")
sconn = get_sqlite_connection()
cur = sconn.cursor()
cur.execute("SELECT account_key, identifier, full_name, created_at FROM user_accounts;")
print("SQLite user_accounts:", cur.fetchall())
cur.execute("SELECT account_key, full_name, email, location FROM user_profiles;")
print("SQLite user_profiles:", cur.fetchall())
sconn.close()
