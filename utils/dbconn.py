from psycopg2.extras import RealDictCursor

import psycopg2
import os

# Database connection function
def get_db_connection():
    return psycopg2.connect(
        host="localhost",
        database="shoplinkdata",
        user=os.getenv("DB_USER", "santripped"),  # Default to your username
        password=os.getenv("DB_PASSWORD", ""),    # Add password if needed
        port="5432"
    )