import os
from dotenv import load_dotenv
import mysql.connector
from mysql.connector import Error

load_dotenv()

INDIVIDUAL_CONTACT_TYPE  = "24f73219-b7e7-44b7-acac-036d77d6639e"
CORPORATE_CONTACT_TYPE   = "bd0a2e6b-e040-4894-a730-b565004aaaf4"

def control_contact_type(contact_type):
    if contact_type == 1:
        return INDIVIDUAL_CONTACT_TYPE
    elif contact_type == 2:
        return CORPORATE_CONTACT_TYPE
    else:
        raise ValueError("Invalid contact type. Use 1 or 2.")

conn = None
cursor = None

try:
    print("🔍 DB_HOST:", os.getenv("DB_HOST"))
    print("🔍 DB_USER:", os.getenv("DB_USER"))
    print("🔍 DATABASE:", os.getenv("DATABASE"))

    conn = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DATABASE")
    )

    if conn.is_connected():
        print(f"✅ Connected to MySQL database on host {os.getenv('DB_HOST')}")

    cursor = conn.cursor()

    query = """
    INSERT INTO contacts (
        id, tenant_id, contact_type_id, phone_number, first_name, last_name, secondary_email,
        date_of_birth, city, created_at, updated_at, is_kyc_verified
    ) VALUES (
        UUID(), %s, %s, %s, %s, %s, %s, %s, %s, NOW(), NOW(), %s
    )
    """

    values = (
        "f5017589-c90d-4a88-8115-d4987f112914",
        "24f73219-b7e7-44b7-acac-036d77d6639e",
        "08012345678",
        "gabriel",
        "johnson",
        "johnson@mailinator.com",
        "1990-05-15",
        "Lagos",
        False
    )

    print("➡️ Running query:", query)
    print("➡️ With values:", values)

    cursor.execute(query, values)
    conn.commit()

    print("✅ Rows affected:", cursor.rowcount)

    cursor.execute("SELECT * FROM contacts ORDER BY created_at DESC LIMIT 1")
    record = cursor.fetchone()
    print("🆕 Last inserted record:", record)
    print("🎉 Contact inserted successfully!")

    

except Error as e:
    print(f"❌ Error: {e}")

finally:
    if cursor:
        cursor.close()
    if conn and conn.is_connected():
        conn.close()
    print("🔒 Connection closed")
