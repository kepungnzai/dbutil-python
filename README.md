# DBUtil

A database utility tool for SQL Server and PostgreSQL.

## Features

- DNS lookup to check if the database host is resolvable.
- Connect to the database using a connection string.
- Discover the database version.
- Create a fixed-column table and load data into it.

## Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/dbutil-python.git
```

2. Install the dependencies using `uv`:

```bash
uv pip install -r requirements.txt
```

## Usage

```bash
dbutil --db-type [sqlserver|postgres] --host [database_host] --connection-string [connection_string]
```

### Options

- `--db-type`: The type of database to connect to. (required)
- `--host`: The database host to connect to. (required)
- `--connection-string`: The connection string to use to connect to the database. (required)
- `--load-data`: Create a table and load data into it.

### Examples

#### SQL Server

```bash
dbutil --db-type sqlserver --host your-sql-server-host --connection-string "DRIVER={ODBC Driver 17 for SQL Server};SERVER=your-sql-server-host;DATABASE=your-database;UID=your-username;PWD=your-password"
```

#### PostgreSQL

```bash
dbutil --db-type postgres --host your-postgres-host --connection-string "dbname=your-database user=your-username password=your-password host=your-postgres-host"
```
