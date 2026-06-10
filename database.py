import os
import psycopg
from psycopg import sql
from dotenv import load_dotenv

load_dotenv()

DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")


def create_new_database(new_db_name):
    connection_string = (
        f"host={DB_HOST} "
        f"port={DB_PORT} "
        f"user={DB_USER} "
        f"password={DB_PASSWORD} "
        f"dbname=postgres"
    )

    with psycopg.connect(connection_string, autocommit=True) as conn:
        with conn.cursor() as cur:
            query = sql.SQL("CREATE DATABASE {}").format(
                sql.Identifier(new_db_name)
            )

            print(f"Creating database: {new_db_name}...")
            cur.execute(query)
            print("Database created successfully!")


def create_table_and_insert_data():
    connection_string = (
        f"host={DB_HOST} "
        f"port={DB_PORT} "
        f"user={DB_USER} "
        f"password={DB_PASSWORD} "
        f"dbname={DB_NAME}"
    )

    with psycopg.connect(connection_string) as conn:
        with conn.cursor() as cur:
            cur.execute("""
                CREATE TABLE IF NOT EXISTS contacts (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    address TEXT,
                    phone_number VARCHAR(20) NOT NULL
                );
            """)

            cur.execute("""
                INSERT INTO contacts (name, address, phone_number)
                VALUES (%s, %s, %s);
            """, (
                "Ahmet Yılmaz",
                "Orhanbey mah. Kelebek sokak No:3, 16670 Osmangazi/Bursa",
                "0535372965"
            ))

        conn.commit()
        print("Table created and data inserted successfully!")


def get_db_connection():
    return psycopg.connect(
        host=DB_HOST,
        port=DB_PORT,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )


if __name__ == "__main__":
    create_new_database(DB_NAME)
    create_table_and_insert_data()