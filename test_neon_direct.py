import sys, os
sys.path.append(r"c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\backend")
from database import get_neon_connection, get_sqlite_connection

conn = get_neon_connection()
print("get_neon_connection() result:", conn)
if conn:
    cur = conn.cursor()
    cur.execute("""
        SELECT a.account_key, a.identifier, a.full_name, a.created_at
        FROM user_accounts a;
    """)
    print("Direct user_accounts in Neon:", cur.fetchall())
    cur.execute("""
        SELECT COALESCE(a.account_key, p.account_key) AS account_key,
               COALESCE(a.identifier, p.email, p.account_key) AS identifier,
               COALESCE(p.full_name, a.full_name, 'Public User') AS full_name
        FROM user_accounts a
        FULL OUTER JOIN user_profiles p ON a.account_key = p.account_key;
    """)
    print("FULL OUTER JOIN in Neon:", cur.fetchall())
    conn.close()
