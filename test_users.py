import sys, os
sys.path.append(r"c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\backend")
from database import get_neon_connection, get_all_users

print("Testing get_all_users():")
users = get_all_users()
print("Count:", len(users))
for u in users:
    print(u)
