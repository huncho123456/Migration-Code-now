import os
from dotenv import load_dotenv
import mysql.connector
from mysql.connector import Error
import csv
from datetime import datetime


load_dotenv()

INDIVIDUAL_CONTACT_TYPE  = "24f73219-b7e7-44b7-acac-036d77d6639e"
COPORATE_CONTACT_TYPE = "bd0a2e6b-e040-4894-a730-b565004aaaf4"
tenant_id = "f5017589-c90d-4a88-8115-d4987f112914"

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
    cursor.execute("SELECT id, email FROM vdt_erp_db.user_logins")

    rows = cursor.fetchall()
    print(f"📝 Total records fetched: {len(rows)}\n")

    for row in rows:
        user_id = row[0]
        email = row[1]
        # print(f"ID: {user_id}, Email: {email}")
        secondary_email = "Victoria.Opadotun@vdtcomms.com.ng"

for row in rows:
    user_id = row[0]
    email = row[1]

    if secondary_email.lower() == email.lower():  # case-insensitive match
        query = """
        INSERT INTO user_logins (
            id, tenant_id, user_login_id, contact_type_id, phone_number, first_name, last_name, secondary_email,
            middle_name, maiden_name, date_of_birth, place_of_birth, city, created_by_id,
            town_of_origin, street_number, nearest_landmark, nationality_country_id,
            created_at, updated_at, is_kyc_verified
        ) VALUES (
            UUID(), %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, NOW(), NOW(), %s
        )
        """
        values = (
            "tenant_id_here",
            user_id,
            "contact_type_id_here",
            "phone_number_here",
            "first_name_here",
            "last_name_here",
            secondary_email,  # insert the secondary email
            "middle_name_here",
            "maiden_name_here",
            "1990-01-01",  # date_of_birth
            "place_of_birth_here",
            "city_here",
            "created_by_id_here",
            "town_of_origin_here",
            "street_number_here",
            "nearest_landmark_here",
            "nationality_country_id_here",
            0  # is_kyc_verified
        )

        cursor.execute(query, values)
        conn.commit()
        print(f"✅ Inserted new user login for {secondary_email}")



                # with open("formal workspacde.csv", newline="", encoding="utf-8") as files:
                #     dic_reader = csv.DictReader(files)
                #     for row in dic_reader:

                #         contact_type_id = row.get("contact_type_id")
                #         id = row.get("id")
                #         organisation_id = row.get("organisation_id")
                #         user_login_id = row.get("user_login_id")
                #         contact_type = row.get("contact_type")
                #         contact_number = row.get("contact_number")
                #         salutation_id = row.get("salutation_id")
                #         last_name = row.get("last_name")
                #         first_name = row.get("first_name")
                #         middle_name = row.get("middle_name")
                #         maiden_name = row.get("maiden_name")
                #         phone_number = row.get("phone_number")
                #         gender_id = row.get("gender_id")
                #         marital_status_id = row.get("marital_status_id")
                #         religion_id = row.get("religion_id")
                #         date_of_birth = row.get("date_of_birth")
                #         place_of_birth = row.get("place_of_birth")
                #         town_of_origin = row.get("town_of_origin")
                #         nationality_ward_id = row.get("nationality_ward_id")
                #         nin = row.get("nin")
                #         street_number = row.get("street_number")
                #         nearest_landmark = row.get("nearest_landmark")
                #         geo_tag = row.get("geo_tag")
                #         city = row.get("city")
                #         street_name = row.get("street_name")
                #         ward_id = row.get("ward_id")
                #         profile_pix = row.get("profile_pix")
                #         parent_id = row.get("parent_id")
                #         employee_range_id = row.get("employee_range_id")
                #         source_id = row.get("source_id")
                #         company_name = row.get("company_name")
                #         company_short_name = row.get("company_short_name")
                #         is_registered = row.get("is_registered")
                #         registration_number = row.get("registration_number")
                #         registration_date = row.get("registration_date")
                #         sub_sector_id = row.get("sub_sector_id")
                #         foreign_affliation = row.get("foreign_affliation")
                #         company_address = row.get("company_address")
                #         company_email_address = row.get("company_email_address")
                #         company_phone_number = row.get("company_phone_number")
                #         company_alt_phone_number = row.get("company_alt_phone_number")
                #         company_website = row.get("company_website")
                #         company_logo = row.get("company_logo")
                #         referral_code = row.get("referral_code")
                #         referral_id = row.get("referral_id")
                #         created_at = row.get("created_at")
                #         updated_at = row.get("updated_at")
                #         deleted_at = row.get("deleted_at")
                #         created_by_id = row.get("created_by_id")
                #         updated_by_id = row.get("updated_by_id")
                #         deleted_by_id = row.get("deleted_by_id")
                #         restored_by_id = row.get("restored_by_id")
                #         source_system_id = row.get("source_system_id")
                #         is_kyc_verified = 0


                        # Insert row
                        # cursor.execute(query, values)

                # conn.commit()
                # print(" All contacts inserted with extended fields!")


