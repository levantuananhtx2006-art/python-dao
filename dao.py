import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "eshop.db"


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def init_db() -> None:
    schema_sql = """
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        email VARCHAR(50) NOT NULL UNIQUE,
        password VARCHAR(45) NOT NULL,
        role VARCHAR(45) NOT NULL DEFAULT 'user'
    );

    CREATE TABLE IF NOT EXISTS categories (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name VARCHAR(128) NOT NULL,
        thumbnail VARCHAR(1024)
    );

    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name VARCHAR(128) NOT NULL,
        description TEXT,
        price DECIMAL(10,0) NOT NULL DEFAULT 0,
        quantity INTEGER NOT NULL DEFAULT 0,
        view INTEGER NOT NULL DEFAULT 0,
        category_id INTEGER,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (category_id) REFERENCES categories(id)
    );

    CREATE TABLE IF NOT EXISTS orders (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        code VARCHAR(1028) NOT NULL,
        status VARCHAR(1028) NOT NULL DEFAULT 'pending',
        user_id INTEGER NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id)
    );

    CREATE TABLE IF NOT EXISTS order_items (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        quantity INTEGER NOT NULL DEFAULT 1,
        price DECIMAL(10,0) NOT NULL DEFAULT 0,
        order_id INTEGER NOT NULL,
        product_id INTEGER NOT NULL,
        FOREIGN KEY (order_id) REFERENCES orders(id) ON DELETE CASCADE,
        FOREIGN KEY (product_id) REFERENCES products(id)
    );
    """
    with get_connection() as conn:
        conn.executescript(schema_sql)
        conn.commit()
