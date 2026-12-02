import os
import psycopg
from psycopg.rows import dict_row, DictRow


#solo en dev
from dotenv import load_dotenv

load_dotenv()

def get_connection()->psycopg.Connection[DictRow]:
    return psycopg.Connection[DictRow].connect(
        host=os.environ["DB_HOST"],
        port=int(os.environ["DB_PORT"]),
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        row_factory=dict_row
    )


#testconnection
#connection=get_connection()
#print(connection.closed)


