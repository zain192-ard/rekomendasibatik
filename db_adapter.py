import os
import sqlite3
import pymysql


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SQLITE_DB_PATH = os.getenv("SQLITE_DB_PATH", os.path.join(BASE_DIR, "batik_db.sqlite3"))

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASSWORD", ""),
    "database": os.getenv("DB_NAME", "batik_db"),
    "port": int(os.getenv("DB_PORT", "3306")),
    "connect_timeout": 5,
    "charset": "utf8mb4",
    "cursorclass": pymysql.cursors.DictCursor,
}

DATABASE_ERROR_CLASSES = (pymysql.MySQLError, sqlite3.Error)
DATABASE_INTEGRITY_ERROR_CLASSES = (pymysql.err.IntegrityError, sqlite3.IntegrityError)

_ACTIVE_BACKEND = None
_LAST_MYSQL_ERROR = None


class SQLiteCursorWrapper:
    def __init__(self, cursor):
        self._cursor = cursor

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()
        return False

    @staticmethod
    def _translate_query(query):
        return query.replace("%s", "?")

    def execute(self, query, params=None):
        translated_query = self._translate_query(query)
        if params is None:
            self._cursor.execute(translated_query)
        else:
            self._cursor.execute(translated_query, params)
        return self

    def executemany(self, query, seq_of_params):
        translated_query = self._translate_query(query)
        self._cursor.executemany(translated_query, seq_of_params)
        return self

    def fetchone(self):
        row = self._cursor.fetchone()
        return dict(row) if row is not None else None

    def fetchall(self):
        return [dict(row) for row in self._cursor.fetchall()]

    @property
    def lastrowid(self):
        return self._cursor.lastrowid

    def close(self):
        self._cursor.close()


class SQLiteConnectionWrapper:
    def __init__(self, connection):
        self._connection = connection

    def cursor(self):
        return SQLiteCursorWrapper(self._connection.cursor())

    def commit(self):
        self._connection.commit()

    def rollback(self):
        self._connection.rollback()

    def close(self):
        self._connection.close()


def get_mysql_server_config():
    return {
        "host": DB_CONFIG["host"],
        "user": DB_CONFIG["user"],
        "password": DB_CONFIG["password"],
        "port": DB_CONFIG["port"],
        "connect_timeout": DB_CONFIG["connect_timeout"],
        "charset": DB_CONFIG["charset"],
        "cursorclass": pymysql.cursors.DictCursor,
        "autocommit": True,
    }


def _detect_backend():
    global _LAST_MYSQL_ERROR

    preferred_backend = (os.getenv("DB_BACKEND", "auto") or "auto").strip().lower()

    if preferred_backend == "sqlite":
        return "sqlite"

    try:
        pymysql.connect(**get_mysql_server_config()).close()
        return "mysql"
    except pymysql.MySQLError as error:
        _LAST_MYSQL_ERROR = error
        if preferred_backend == "mysql":
            raise
        return "sqlite"


def get_db_backend():
    global _ACTIVE_BACKEND

    if _ACTIVE_BACKEND is None:
        _ACTIVE_BACKEND = _detect_backend()

    return _ACTIVE_BACKEND


def using_sqlite():
    return get_db_backend() == "sqlite"


def get_last_mysql_error():
    return _LAST_MYSQL_ERROR


def connect_database(include_database=True, force_backend=None):
    backend = force_backend or get_db_backend()

    if backend == "mysql":
        config = dict(DB_CONFIG) if include_database else get_mysql_server_config()
        return pymysql.connect(**config)

    connection = sqlite3.connect(SQLITE_DB_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return SQLiteConnectionWrapper(connection)
