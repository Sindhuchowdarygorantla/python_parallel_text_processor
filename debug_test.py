#!/usr/bin/env python
import sys

print("Python version:", sys.version)
print("Python executable:", sys.executable)

try:
    import mysql.connector
    print("✓ mysql.connector imported OK")
except Exception as e:
    print("✗ Failed to import mysql.connector:")
    print(f"  {type(e).__name__}: {e}")
    sys.exit(1)

try:
    print("Attempting connection to localhost:3306...")
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='root',
        port=3306,
        connection_timeout=5,
        autocommit=False
    )
    print("✓ Connected to MySQL OK")
    conn.close()
except Exception as e:
    print("✗ Failed to connect to MySQL:")
    print(f"  {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print("\nAll checks passed!")
