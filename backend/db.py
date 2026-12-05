import pymysql
from dotenv import load_dotenv
from db_config import get_mysql_connection_options

load_dotenv()

def get_connection():
    return pymysql.connect(
        **get_mysql_connection_options(),
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor 
    )