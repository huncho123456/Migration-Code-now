import os
from dotenv import load_dotenv
import mysql.connector
from mysql.connector import Error
import uuid
from datetime import datetime

load_dotenv()

conn = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DATABASE")
)

if conn.is_connected():
    print("✅ Connected to MySQL database")

cursor = conn.cursor()

# Generate a new secret key
new_secret_key = str(uuid.uuid4())

# Update query to set the new secret key for the user
update_secret_key_query = "UPDATE user_logins SET secret_key = %s WHERE email = %s"

# Values for the query
values = (new_secret_key, "mike@mailinator.com")

# Execute the update query
cursor.execute(update_secret_key_query, values)
conn.commit()

print(f"✅ Updated secret key for user {values[1]} to {new_secret_key}")