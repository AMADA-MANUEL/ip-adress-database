import sqlite3
from datetime import datetime


conn = sqlite3.connect("IP_adress.db")
cursor = conn.cursor()

username = "admin"
ip_address = "192.168.1.50"
status = "fail"


cursor.execute("""
INSERT INTO login_attempts (username, ip_address, status, timestamp)
VALUES (?, ?, ?, ?)
""", (username, ip_address, status, datetime.now()))

conn.commit()
conn.close()
