import pymysql
import pymysql.cursors
import os
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    host = os.getenv('MYSQL_HOST', 'localhost')
    is_remote = host != 'localhost' and host != '127.0.0.1'

    kwargs = dict(
        host        = host,
        user        = os.getenv('MYSQL_USER',     'root'),
        password    = os.getenv('MYSQL_PASSWORD', ''),
        database    = os.getenv('MYSQL_DB',       'quiz'),
        port        = int(os.getenv('MYSQL_PORT', 3306)),
        charset     = 'utf8mb4',
        connect_timeout = 30,
        cursorclass = pymysql.cursors.DictCursor,
    )

    # Aiven wajib SSL
    if is_remote:
        kwargs['ssl'] = {'ssl': {}}

    return pymysql.connect(**kwargs)

def get_cursor():
    conn = get_connection()
    return conn, conn.cursor()

def commit(conn):
    conn.commit()

def close(conn, cur):
    cur.close()
    conn.close()
