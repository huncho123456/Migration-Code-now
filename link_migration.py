import os
from dotenv import load_dotenv
import mysql.connector
from mysql.connector import Error
import csv
from datetime import datetime

load_dotenv()

 # DB1 connection
conn = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DATABASE")
    )
print("✅ Connected to MySQL database 1" if conn.is_connected() else "❌ Failed DB1 connection")

cursor = conn.cursor(dictionary=True)