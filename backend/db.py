import os
import psycopg2


def get_db_connection():

    connection = psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        database=os.getenv("DB_NAME", "fruitvote"),
        user=os.getenv("DB_USER", "fruituser"),
        password=os.environ["DB_PASSWORD"],
        port=os.getenv("DB_PORT", "5432")
    )

    return connection
