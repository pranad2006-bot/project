
import mysql.connector
from config import DB_CONFIG

conn = None

try:


    conn = mysql.connector.connect(**DB_CONFIG)

    if conn.is_connected():
        print("Database connected successfully!")

except mysql.connector.Error as e:
    print("Database connection failed:", e)

finally:
    if conn is not None and conn.is_connected():
        conn.close()
        print("Database connection closed.")
