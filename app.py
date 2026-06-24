from flask import Flask, request
from database import get_db_connection

import json

app = Flask(__name__)

@app.route("/")
def home():
    return "Phonebook API is running"


@app.route("/contacts", methods=["GET"])
def contacts():
    contacts = run_query(
        "SELECT name, address, phone_number FROM contacts;"
    )

    result = []

    for contact in contacts:
        result.append(
            f"{contact[0]} - {contact[1]} - {contact[2]}"
        )

    return "<br>".join(result)


@app.route("/contacts", methods=["POST"])
def add_contact_api():
    data = request.get_json()

    name = data["name"]
    address = data["address"]
    phone_number = data["phone_number"]

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO contacts (name, address, phone_number)
        VALUES (%s, %s, %s);
        """,
        (name, address, phone_number)
    )

    conn.commit()

    cur.close()
    conn.close()

    return "Kişi başarıyla eklendi."

@app.route("/contact/<name>", methods=["DELETE"])
def delete_contact_api(name):
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute(
        """
        DELETE FROM contacts
        WHERE name = %s;
        """,
        (name,)
    )

    deleted_rows = cur.rowcount
    conn.commit()

    cur.close()
    conn.close()

    if deleted_rows == 0:
        return "Bu isimde kişi bulunamadı."

    return "Kişi başarıyla silindi."


def run_query(query):
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute(query)
    result = cur.fetchall()

    cur.close()
    conn.close()

    return result


@app.route("/contacts/<name>")
def get_contact_by_name(name):
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute(
        """
        SELECT name, address, phone_number
        FROM contacts
        WHERE name = %s;
        """,
        (name,)
    )

    contact = cur.fetchone()
    

    cur.close()
    conn.close()

    if contact is None:
        return "Bu isimde kişi bulunamadı."

    return f"""
    İsim: {contact[0]}<br>
    Adres: {contact[1]}<br>
    Telefon: {contact[2]}
    """

@app.route('/name')
def get_names():
    names = run_query(
    "SELECT name FROM contacts;"
)

    result = [name[0] for name in names]

    return "<br>".join(result)

  

@app.route('/phonenumber')
def get_phone_numbers():
   phone_numbers = run_query(
    "SELECT phone_number FROM contacts;"
)   

   result = [phone_number[0] for phone_number in phone_numbers]

   return "<br>".join(result)


@app.route('/address')
def get_addresses():
    addresses = run_query(
    "SELECT address FROM contacts;"
)

    result = [address[0] for address in addresses]

    return "<br>".join(result)



if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True)