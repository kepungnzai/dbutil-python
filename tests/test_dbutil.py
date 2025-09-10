import unittest
from unittest.mock import patch, MagicMock
import socket
from dbutil.dbutil import DbUtil, SqlServerUtil, PostgresUtil

class TestDbUtil(unittest.TestCase):

    def test_dns_lookup_success(self):
        db_util = DbUtil("sqlserver", "")
        with patch('socket.gethostbyname', return_value='127.0.0.1') as mock_gethostbyname:
            self.assertTrue(db_util.dns_lookup("localhost"))
            mock_gethostbyname.assert_called_once_with("localhost")

    def test_dns_lookup_failure(self):
        db_util = DbUtil("sqlserver", "")
        with patch('socket.gethostbyname', side_effect=socket.gaierror) as mock_gethostbyname:
            self.assertFalse(db_util.dns_lookup("unknownhost"))
            mock_gethostbyname.assert_called_once_with("unknownhost")

class TestSqlServerUtil(unittest.TestCase):

    @patch('dbutil.dbutil.pyodbc')
    def test_connect_success(self, mock_pyodbc):
        sql_util = SqlServerUtil("sqlserver", "test_connection_string")
        sql_util.connect()
        mock_pyodbc.connect.assert_called_once_with("test_connection_string")

    @patch('dbutil.dbutil.pyodbc')
    def test_connect_failure(self, mock_pyodbc):
        mock_pyodbc.connect.side_effect = Exception("Connection error")
        sql_util = SqlServerUtil("sqlserver", "test_connection_string")
        sql_util.connect()
        mock_pyodbc.connect.assert_called_once_with("test_connection_string")

    @patch('dbutil.dbutil.pyodbc')
    def test_discover_version(self, mock_pyodbc):
        mock_connection = MagicMock()
        mock_cursor = MagicMock()
        mock_cursor.fetchone.return_value = ["SQL Server 2019"]
        mock_connection.cursor.return_value = mock_cursor
        mock_pyodbc.connect.return_value = mock_connection

        sql_util = SqlServerUtil("sqlserver", "test_connection_string")
        sql_util.connect()
        sql_util.discover_version()

        mock_cursor.execute.assert_called_once_with("SELECT @@VERSION")

    @patch('dbutil.dbutil.pyodbc')
    def test_create_table_and_load_data(self, mock_pyodbc):
        mock_connection = MagicMock()
        mock_cursor = MagicMock()
        mock_connection.cursor.return_value = mock_cursor
        mock_pyodbc.connect.return_value = mock_connection

        sql_util = SqlServerUtil("sqlserver", "test_connection_string")
        sql_util.connect()
        sql_util.create_table_and_load_data()

        self.assertTrue(mock_cursor.execute.call_count > 10)
        mock_connection.commit.assert_called_once()

class TestPostgresUtil(unittest.TestCase):

    @patch('dbutil.dbutil.psycopg2')
    def test_connect_success(self, mock_psycopg2):
        pg_util = PostgresUtil("postgres", "test_connection_string")
        pg_util.connect()
        mock_psycopg2.connect.assert_called_once_with("test_connection_string")

    @patch('dbutil.dbutil.psycopg2')
    def test_connect_failure(self, mock_psycopg2):
        mock_psycopg2.connect.side_effect = Exception("Connection error")
        pg_util = PostgresUtil("postgres", "test_connection_string")
        pg_util.connect()
        mock_psycopg2.connect.assert_called_once_with("test_connection_string")

    @patch('dbutil.dbutil.psycopg2')
    def test_discover_version(self, mock_psycopg2):
        mock_connection = MagicMock()
        mock_cursor = MagicMock()
        mock_cursor.fetchone.return_value = ["PostgreSQL 13"]
        mock_connection.cursor.return_value = mock_cursor
        mock_psycopg2.connect.return_value = mock_connection

        pg_util = PostgresUtil("postgres", "test_connection_string")
        pg_util.connect()
        pg_util.discover_version()

        mock_cursor.execute.assert_called_once_with("SELECT version()")

    @patch('dbutil.dbutil.psycopg2')
    def test_create_table_and_load_data(self, mock_psycopg2):
        mock_connection = MagicMock()
        mock_cursor = MagicMock()
        mock_connection.cursor.return_value = mock_cursor
        mock_psycopg2.connect.return_value = mock_connection

        pg_util = PostgresUtil("postgres", "test_connection_string")
        pg_util.connect()
        pg_util.create_table_and_load_data()

        self.assertTrue(mock_cursor.execute.call_count > 10)
        mock_connection.commit.assert_called_once()

if __name__ == '__main__':
    unittest.main()