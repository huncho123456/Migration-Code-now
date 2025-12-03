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
new_secret_key = "M7422IVA5TWSDJFIRQXZHE2BMXMYBGDS"

# Update query to set the new secret key and mark is_two_factor_registered as True
update_query = """
    UPDATE user_logins 
    SET secret_key = %s, is_two_factor_registered = %s 
    WHERE email = %s
"""

# Values for the query
values = (new_secret_key, False, "mike@mailinator.com")

# Execute the update query
cursor.execute(update_query, values)
conn.commit()

print(f"✅ Updated secret key and two-factor registration for user {values[2]} to {new_secret_key}")