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
target_id = "569"
target_email = "Victoria.Opadotun@vdtcomms.com.ng"
test_mail = "micheal@mailinator.com"
REGLION_CHRISITIANITY = "2ef294ee-32b6-44db-b3d2-6f00091c8989"
REGLION_ISLAM = "afa3f949-962b-4fe1-afa8-73deed98d3e1"
REGION_OTHER = "46e5e157-515f-4822-a5a7-5b76a3d5172a"
salutation_MRS = "10e20f23-6407-405f-b5e3-87bf89c56ec9"
salutation_MR = "25ba6d57-c47a-4f44-b4cc-488051c02c26"
salutation_DR = "c9d9fd67-4dde-4778-a1ed-1e8791479d4b"
salutation_MISS = "f870eb5d-79b3-4e11-a06e-c999655cae49"
FEMALE = "01767eb5-7f36-4856-b58e-0a8632301d65"
GENDER_OTHER = "301fb793-882f-4f39-97ae-1580ab15fa62"
MALE = "aa1b109a-b6af-4597-a3bd-9f9461680c32"
continent = "53a9ab2a-0db5-4254-b915-f6edb377bde8"
conutry = "4f6f7dbe-7dab-4077-872f-fea2f6106f7b"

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
    
def control_religion(woreligion_id):
    if religion_id == 1:
        return REGLION_CHRISITIANITY
    elif religion_id == 2:
        return REGLION_ISLAM
    else:
        return REGION_OTHER

def control_salutations_id(salutation_id):
    if salutation_id == 2:
        return salutation_MRS
    elif salutation_id == 1:
        return salutation_MR
    elif salutation_id == 3:
        return salutation_DR
    elif salutation_id == 4:
        return salutation_MISS
    else:
        return None
def control_gender(gender_id):
    if gender_id == 1:
        return MALE
    elif gender_id == 2:
        return FEMALE
    else:
        return GENDER_OTHER
def control_marital_status(marital_status_id):
    if marital_status_id == 2:
        return "91d19087-4a42-432b-a0db-dc614f7bef96"  # Single
    elif marital_status_id == 3:
        return "058b6bb4-e1a5-4a41-b866-d608705d0b69"  # Married
    elif marital_status_id == 4:
        return "30f46057-7a6a-4380-a326-ddefc7780018"  # Divorced
    elif marital_status_id == 5:
        return "ce6e0190-fb31-480f-a595-6edd7f110df6"  # Widowed
    else:
        return None  
    


try:
 # DB1 connection
    conn1 = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DATABASE")
    )
    print("✅ Connected to MySQL database 1" if conn1.is_connected() else "❌ Failed DB1 connection")

# DB2 connection
    conn2 = mysql.connector.connect(
        host=os.getenv("DB_HOST_2"),
        user=os.getenv("DB_USER_2"),
        password=os.getenv("DB_PASSWORD_2"),
        database=os.getenv("DATABASE_2")
    )
    print("✅ Connected to MySQL database 2" if conn2.is_connected() else "❌ Failed DB2 connection")

 # Cursors
    cursor1 = conn1.cursor()
    cursor2 = conn2.cursor()
    cursor3 = conn2.cursor()

    cursor1 = conn1.cursor(dictionary=True)
    cursor2= conn2.cursor(dictionary=True)
    cursor3= conn2.cursor(dictionary=True)

    """OLD WORKSPACE CONTACTS"""
    query_contact = "SELECT * FROM pa_system.contacts"
    cursor3.execute(query_contact)

    contacts = cursor3.fetchall()
    for contact in contacts:
        contact_id = contact['id']
        organisation_id = contact['organisation_id']
        user_login_id = None
        contact_type = contact['contact_type']
        contact_number = contact['contact_number']
        salutation_id = contact['salutation_id']
        last_name = contact['last_name']
        first_name = contact['first_name']
        middle_name = contact['middle_name']
        maiden_name = contact['maiden_name']
        phone_number = contact['phone_number']
        gender_id = contact['gender_id']
        marital_status_id = contact['marital_status_id']
        religion_id = contact['religion_id']
        date_of_birth = contact['date_of_birth']
        place_of_birth = contact['place_of_birth']
        town_of_origin = contact['town_of_origin']
        nationality_ward_id = contact['nationality_ward_id']
        nin = contact['nin']
        street_number = contact['street_number']
        nearest_landmark = contact['nearest_landmark']
        geo_tag = contact['geo_tag']
        city = contact['city']
        street_name = contact['street_name']
        ward_id = contact['ward_id']
        profile_pix = contact['profile_pix']
        parent_id = contact['parent_id']
        employee_range_id = contact['employee_range_id']
        source_id = contact['source_id']
        company_name = contact['company_name']
        company_short_name = contact['company_short_name']
        is_registered = contact['is_registered']
        registration_number = contact['registration_number']
        registration_date = contact['registration_date']
        sub_sector_id = contact['sub_sector_id']
        foreign_affiliation = contact['foreign_affliation']
        company_address = contact['company_address']
        company_email_address = contact['company_email_address']
        company_phone_number = contact['company_phone_number']
        company_alt_phone_number = contact['company_alt_phone_number']
        company_website = contact['company_website']
        company_logo = contact['company_logo']
        referral_code = contact['referral_code']
        referral_id = contact['referral_id']
        created_at = contact['created_at']
        updated_at = contact['updated_at']
        deleted_at = contact['deleted_at']
        created_by_id = contact['created_by_id']
        updated_by_id = contact['updated_by_id']
        deleted_by_id = contact['deleted_by_id']
        restored_by_id = contact['restored_by_id']
        source_system_id = contact['source_system_id']
    

# FETCH THE EMAIL OF THE USER ID BY CONTACT ID
        """FETCH USER_LOGIN FROM pa_system"""
        query = """SELECT c.user_login_id, c.first_name, c.last_name,c.middle_name,c.phone_number,
        c.date_of_birth, c.city, u.id AS user_login_id, u.password,u.secret_key,
        u.email,u.is_active FROM pa_system.contacts AS c INNER JOIN pa_system.user_logins AS u 
        ON c.user_login_id = u.id WHERE u.id = %s """

        cursor = conn2.cursor(dictionary=True)
        cursor.execute(query, (contact_id,))
        records = cursor.fetchall()  # Fetch all results as a list of dictionaries

        if records:  
            for record in records:
                first_name = record['first_name']
                middle_name = record['middle_name']
                last_name = record['last_name']
                email = record['email']
                phone_number = record['phone_number']
                city = record['city']
                dob = record['date_of_birth']
                login_id = record['user_login_id']
                active = record['is_active']
                is_kyc_verified = 0  # default

                # print( email, first_name, last_name, phone_number, city, dob, login_id, active)
       


                insert_contact_query = """
                    INSERT INTO contacts (
                        id, tenant_id, user_login_id, phone_number, last_name, first_name, middle_name, 
                        maiden_name, place_of_birth, date_of_birth, town_of_origin, street_number, 
                        nearest_landmark, city, profile_pic_url, secondary_email, created_by_id, 
                        deleted_by_id, restored_by_id, updated_by_id, created_at, updated_at, 
                        contact_type_id, salutation_id, gender_id, marital_status_id, nin, 
                        nationality_continent_id, nationality_country_id, nationality_zone_id, 
                        nationality_state_id, nationality_lga_id, nationality_ward_id, legal_name, 
                        short_name, is_foreign_affiliate, is_registered, registration_number, 
                        registration_date, alternative_phone_number, website, street_name, town_city, 
                        geo_tag, address_continent_id, address_country_id, address_zone_id, 
                        address_state_id, address_lga_id, address_ward_id, deleted_at, contact_group_id, 
                        is_kyc_verified, contact_branch_id
                    ) VALUES (
                        %s, %s, %s, %s, %s, %s, %s, 
                        %s, %s, %s, %s, %s, %s, %s, %s, 
                        %s, %s, %s, %s, %s, 
                        NOW(), NOW(), %s, 
                        %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, 
                        %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, 
                        %s, %s, %s, %s, %s, %s
                    )
                    """

            contacts_values = (
                tenant_id,              # tenant_id
                user_login_id,        # user_login_id
                phone_number,           # phone_number
                last_name,              # last_name
                first_name,             # first_name
                middle_name,            # middle_name
                maiden_name,                   # maiden_name
                place_of_birth,                   # place_of_birth
                date_of_birth,          # date_of_birth
                town_of_origin,                   # town_of_origin
                street_number,                   # street_number
                nearest_landmark,                   # nearest_landmark
                city,                   # city
                None,                   # profile_pic_url
                email,                  # secondary_email
                None,                   # created_by_id
                None,                   # deleted_by_id
                None,                   # restored_by_id
                None,                   # updated_by_id
                control_contact_type(contact_type),  # contact_type_id (corporate)
                control_salutations_id(salutation_id),    # salutation_id
                control_gender(gender_id),                   # gender_id
                control_marital_status(marital_status_id),      # marital_status_id
                nin,                   # nin
                continent,                   # nationality_continent_id
                conutry,                   # nationality_country_id
                None,                   # nationality_zone_id
                None,                   # nationality_state_id
                None,                   # nationality_lga_id
                None,                   # nationality_ward_id
                None,                   # legal_name
                None,                   # short_name
                '0',                    # is_foreign_affiliate
                '0',                    # is_registered
                None,                   # registration_number
                None,                   # registration_date
                None,                   # alternative_phone_number
                None,                   # website
                street_name,                   # street_name
                None,                   # town_city
                None,                   # geo_tag
                None,                   # address_continent_id
                None,                   # address_country_id
                None,                   # address_zone_id
                None,                   # address_state_id
                None,                   # address_lga_id
                None,                   # address_ward_id
                None,                   # deleted_at
                None,                   # contact_group_id
                '0',                    # is_kyc_verified
                None                    # contact_branch_id
            )

            # print(email)
            # cursor.execute(insert_contact_query, contacts_values)

            # print(contacts_values)

            # conn1.commit()
            # print("🎉 Contact inserted successfully into DB2")

            
            # """FETCH USER_LOGIN_ID FROM vdt_erp_db"""
            # query = "SELECT id, email, password, secret_key, is_active, is_two_factor_registered, is_root_user FROM vdt_erp_db.user_logins WHERE email = %s"
            # cursor1.execute(query, [email]) 

            # user = cursor1.fetchone()

            # if user:
            #     worspace_id = user['id']
            #     worspace_email = user['email'] 
            #     worspace_password = user['password']
            #     worspace_secret_key = user['secret_key']
            #     is_active = user['is_active']
            #     is_two_factor_registered = user['is_two_factor_registered']
            #     is_root_user = user['is_root_user']
            #     print( worspace_id)
            # else:
            #     print("❌ No user found in DB1")

            # if not worspace_id:
            #     update_query = """
            #         UPDATE users
            #         SET user_login_id = %s
            #         WHERE tenant_id = %s
            #     """
            #     # cursor1.execute(update_query, (user_login_id, tenant_id))
            #     # conn1.commit()
            #     # print("🔄 user_login_id updated because workspace_id is missing.")


except Error as e:
    print(f"❌ MySQL Error: {e}")

finally:
    if 'cursor1' in locals():
        cursor1.close()
    if 'cursor2' in locals():
        cursor2.close()
    if 'conn1' in locals() and conn1.is_connected():
        conn1.close()
    if 'conn2' in locals() and conn2.is_connected():
        conn2.close()
    print("🔒 Connections closed")
