import os
import sys
import uvicorn
import database
from server import app

if sys.stdout and hasattr(sys.stdout, 'reconfigure'):
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass
if sys.stderr and hasattr(sys.stderr, 'reconfigure'):
    try:
        sys.stderr.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass

def main():
    print("==================================================================")
    print("  [EcoPulse] Environmental Pollution Backend Server               ")
    print("==================================================================")
    print("  Database: Neon PostgreSQL Cloud / SQLite local fallback")
    print("  Server URL: http://0.0.0.0:8000")
    print("  Swagger Docs: http://127.0.0.1:8000/docs")
    print("==================================================================")
    
    # Initialize database tables
    database.init_db()
    
    # Start uvicorn server (uses Render's dynamic PORT env var or 8000 locally)
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)

if __name__ == "__main__":
    main()
