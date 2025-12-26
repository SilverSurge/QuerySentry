import os 
import psycopg2 
from psycopg2 import OperationalError

# test database connection
def test_connection():
    try:
        conn = psycopg2.connect(
            host=os.environ["DB_HOST"],
            database=os.environ["DB_NAME"],
            user=os.environ["DB_USER"],
            password=os.environ["DB_PASSWORD"],
            port=5432
        )
        conn.close()
        print("[TestConnection] connection successful")
        return True
    except OperationalError as e:
        print("[TestConnection] connection failed:", e)
        return False

# initialize database
def initialize_db():
    try:
        conn = psycopg2.connect(
            host=os.environ["DB_HOST"],
            database=os.environ["DB_NAME"],
            user=os.environ["DB_USER"],
            password=os.environ["DB_PASSWORD"],
            port=5432
        )
        cursor = conn.cursor()

        cursor.execute("""
            SELECT EXISTS (
                SELECT FROM information_schema.tables 
                WHERE table_name = 'users'
            );
        """)
        exists = cursor.fetchone()[0]

        if not exists:
            print("[InitializeDB] initializing database from init.sql")
            with open("/var/task/init.sql", "r") as f:
                cursor.execute(f.read())
            conn.commit()
        else:
            print("[InitializeDB] database already initialized")

        cursor.close()
        conn.close()
        return True

    except Exception as e:
        print("[InitializeDB] initialization failed:", e)
        return False

# fetch schem metadata
def fetch_schema_metadata():
    conn = psycopg2.connect(
        host=os.environ["DB_HOST"],
        database=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        port=5432
    )

    cursor = conn.cursor()

    metadata = {
        "tables": {},
        "foreign_keys": [],
        "primary_keys": {},
        "unique_constraints": {},
        "enums": {}
    }

    # 1. tables & Columns
    cursor.execute("""
        SELECT table_name, column_name
        FROM information_schema.columns
        WHERE table_schema = 'public'
        ORDER BY table_name, ordinal_position;
    """)
    for table, column in cursor.fetchall():
        metadata["tables"].setdefault(table, []).append(column)

    # 2. primary keys
    cursor.execute("""
        SELECT
            tc.table_name,
            kcu.column_name
        FROM information_schema.table_constraints tc
        JOIN information_schema.key_column_usage kcu
            ON tc.constraint_name = kcu.constraint_name
        WHERE tc.constraint_type = 'PRIMARY KEY'
          AND tc.table_schema = 'public';
    """)
    for table, column in cursor.fetchall():
        metadata["primary_keys"].setdefault(table, []).append(column)

    # 3. Unique Constraints
    cursor.execute("""
        SELECT
            tc.table_name,
            kcu.column_name
        FROM information_schema.table_constraints tc
        JOIN information_schema.key_column_usage kcu
            ON tc.constraint_name = kcu.constraint_name
        WHERE tc.constraint_type = 'UNIQUE'
          AND tc.table_schema = 'public';
    """)
    for table, column in cursor.fetchall():
        metadata["unique_constraints"].setdefault(table, []).append(column)

    # 4. foreign keys
    cursor.execute("""
        SELECT
            tc.table_name,
            kcu.column_name,
            ccu.table_name,
            ccu.column_name
        FROM information_schema.table_constraints tc
        JOIN information_schema.key_column_usage kcu
            ON tc.constraint_name = kcu.constraint_name
        JOIN information_schema.constraint_column_usage ccu
            ON ccu.constraint_name = tc.constraint_name
        WHERE tc.constraint_type = 'FOREIGN KEY'
          AND tc.table_schema = 'public';
    """)
    for src_table, src_col, tgt_table, tgt_col in cursor.fetchall():
        metadata["foreign_keys"].append({
            "from": f"{src_table}.{src_col}",
            "to": f"{tgt_table}.{tgt_col}"
        })

    # 5. enum types
    cursor.execute("""
        SELECT
            t.typname AS enum_name,
            e.enumlabel AS enum_value
        FROM pg_type t
        JOIN pg_enum e ON t.oid = e.enumtypid
        JOIN pg_namespace n ON n.oid = t.typnamespace
        WHERE n.nspname = 'public';
    """)
    for enum_name, enum_value in cursor.fetchall():
        metadata["enums"].setdefault(enum_name, []).append(enum_value)

    cursor.close()
    conn.close()

    return metadata
