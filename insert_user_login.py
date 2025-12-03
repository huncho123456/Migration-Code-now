import os
from dotenv import load_dotenv
import mysql.connector
from mysql.connector import Error
import csv
import uuid
from datetime import datetime

load_dotenv()

INDIVIDUAL_CONTACT_TYPE  = "24f73219-b7e7-44b7-acac-036d77d6639e"
COPORATE_CONTACT_TYPE = "bd0a2e6b-e040-4894-a730-b565004aaaf4"
tenant_id = "f5017589-c90d-4a88-8115-d4987f112914"
target_id = "569"
target_email = "Victoria.Opadotun@vdtcomms.com.ng"
test_mail = "mike@mailinator.com"
password = "$2b$12$W1vPBlgXZByBhFf7NjGOqOKsTC.MNhtPlgTLmLqoQPccnNqHueJ1u"



def format_date(date_str):
    if not date_str or date_str in ["0000-00-00", ""]:
        return None 
    try:
        dt = datetime.strptime(date_str, "%Y-%m-%d")
        return dt.strftime("%Y-%m-%d")  
    except ValueError:
        try:
            dt = datetime.strptime(date_str, "%d/%m/%Y")
            return dt.strftime("%Y-%m-%d")
        except ValueError:
            return None  

def control_contact_type(contact_type):
    if contact_type == 1:
        return INDIVIDUAL_CONTACT_TYPE
    elif contact_type == 2:
        return COPORATE_CONTACT_TYPE
    else:
        return INDIVIDUAL_CONTACT_TYPE

conn = mysql.connector.connect(
host=os.getenv("DB_HOST"),
user=os.getenv("DB_USER"),
password=os.getenv("DB_PASSWORD"),
database=os.getenv("DATABASE")
)

if conn.is_connected():
    print("✅ Connected to MySQL database")

cursor = conn.cursor()
insert_user_login_query = "INSERT INTO user_logins (id, email, password, secret_key, is_active, is_two_factor_registered, is_root_user, created_at, updated_at) VALUES (%s, %s, %s, %s, %s, %s, %s, NOW(), NOW())"

values = (
    str(uuid.uuid4()),  # Generate a unique ID
    test_mail,
    password,
    None,
    True,
    0,
    0
)
# cursor.execute(insert_user_login_query, values)
# print("created")
# conn.commit()