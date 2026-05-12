import psycopg2 as pg

from config import settings

connection_string = (
    f"dbname={settings.DATABASE_NAME} "
    f"user={settings.DATABASE_USERNAME} "
    f"password={settings.DATABASE_PASSWORD} "
    f"host={settings.DATABASE_HOSTNAME} "
    f"port={settings.DATABASE_PORT}"
)

with pg.connect(connection_string) as conn:
    if conn:
        print("Connected to the database")
    else:
        print("Failed to connect to the database")
