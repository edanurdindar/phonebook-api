from database import get_db_connection


def add_contact():
    name = input("İsim ve soyisim giriniz: ")
    address = input("Adres giriniz: ")
    phone_number = input("Telefon numarası giriniz: ")

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO contacts (name, address, phone_number)
        VALUES (%s, %s, %s);
    """, (name, address, phone_number))

    conn.commit()

    cur.close()
    conn.close()

    print("Kişi başarıyla veritabanına eklendi.")


if __name__ == "__main__":
    add_contact()