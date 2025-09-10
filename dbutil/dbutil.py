import argparse
import socket
import pyodbc
import psycopg2

class DbUtil:
    def __init__(self, db_type, connection_string):
        self.db_type = db_type
        self.connection_string = connection_string
        self.connection = None

    def dns_lookup(self, host):
        try:
            socket.gethostbyname(host)
            print(f"DNS lookup for {host} successful.")
            return True
        except socket.gaierror:
            print(f"DNS lookup for {host} failed.")
            return False

    def connect(self):
        raise NotImplementedError("Subclasses must implement this method.")

    def discover_version(self):
        raise NotImplementedError("Subclasses must implement this method.")

    def create_table_and_load_data(self):
        raise NotImplementedError("Subclasses must implement this method.")

class SqlServerUtil(DbUtil):
    def connect(self):
        try:
            self.connection = pyodbc.connect(self.connection_string)
            print("Successfully connected to SQL Server.")
        except Exception as e:
            print(f"Failed to connect to SQL Server: {e}")

    def discover_version(self):
        if self.connection:
            try:
                cursor = self.connection.cursor()
                cursor.execute("SELECT @@VERSION")
                version = cursor.fetchone()
                print(f"SQL Server version: {version[0]}")
            except Exception as e:
                print(f"Failed to discover SQL Server version: {e}")

    def create_table_and_load_data(self):
        if self.connection:
            try:
                cursor = self.connection.cursor()
                cursor.execute("""
                    IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='gemini_test' and xtype='U')
                    CREATE TABLE gemini_test (
                        id INT PRIMARY KEY,
                        name VARCHAR(255)
                    )
                """)
                print("Table 'gemini_test' created or already exists.")
                for i in range(10):
                    cursor.execute("INSERT INTO gemini_test (id, name) VALUES (?, ?)", i, f"test_name_{i}")
                    print(f"Inserted row {i}")
                self.connection.commit()
            except Exception as e:
                print(f"Failed to create table and load data: {e}")

class PostgresUtil(DbUtil):
    def connect(self):
        try:
            self.connection = psycopg2.connect(self.connection_string)
            print("Successfully connected to PostgreSQL.")
        except Exception as e:
            print(f"Failed to connect to PostgreSQL: {e}")

    def discover_version(self):
        if self.connection:
            try:
                cursor = self.connection.cursor()
                cursor.execute("SELECT version()")
                version = cursor.fetchone()
                print(f"PostgreSQL version: {version[0]}")
            except Exception as e:
                print(f"Failed to discover PostgreSQL version: {e}")

    def create_table_and_load_data(self):
        if self.connection:
            try:
                cursor = self.connection.cursor()
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS gemini_test (
                        id INT PRIMARY KEY,
                        name VARCHAR(255)
                    )
                """)
                print("Table 'gemini_test' created or already exists.")
                for i in range(10):
                    cursor.execute("INSERT INTO gemini_test (id, name) VALUES (%s, %s)", (i, f"test_name_{i}"))
                    print(f"Inserted row {i}")
                self.connection.commit()
            except Exception as e:
                print(f"Failed to create table and load data: {e}")

def main():
    parser = argparse.ArgumentParser(description="Database utility tool.")
    parser.add_argument("--db-type", required=True, choices=["sqlserver", "postgres"], help="Database type.")
    parser.add_argument("--host", required=True, help="Database host.")
    parser.add_argument("--connection-string", required=True, help="Database connection string.")
    parser.add_argument("--load-data", action="store_true", help="Create a table and load data.")

    args = parser.parse_args()

    if args.db_type == "sqlserver":
        db_util = SqlServerUtil(args.db_type, args.connection_string)
    elif args.db_type == "postgres":
        db_util = PostgresUtil(args.db_type, args.connection_string)

    if db_util.dns_lookup(args.host):
        db_util.connect()
        db_util.discover_version()
        if args.load_data:
            db_util.create_table_and_load_data()

if __name__ == "__main__":
    main()
