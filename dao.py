from typing import List, Optional
from db import get_connection
from models import User, Category, Product, Order, OrderItem


class UserDAO:
    def create(self, user: User) -> int:
        with get_connection() as conn:
            cur = conn.execute(
                "INSERT INTO users (email, password, role) VALUES (?, ?, ?)",
                (user.email, user.password, user.role),
            )
            conn.commit()
            return cur.lastrowid

    def get_all(self) -> List[User]:
        with get_connection() as conn:
            rows = conn.execute("SELECT id, email, password, role FROM users").fetchall()
            return [User(**dict(r)) for r in rows]

    def get_by_id(self, user_id: int) -> Optional[User]:
        with get_connection() as conn:
            row = conn.execute(
                "SELECT id, email, password, role FROM users WHERE id = ?", (user_id,)
            ).fetchone()
            return User(**dict(row)) if row else None

    def update(self, user: User) -> bool:
        with get_connection() as conn:
            cur = conn.execute(
                "UPDATE users SET email = ?, password = ?, role = ? WHERE id = ?",
                (user.email, user.password, user.role, user.id),
            )
            conn.commit()
            return cur.rowcount > 0

    def delete(self, user_id: int) -> bool:
        with get_connection() as conn:
            cur = conn.execute("DELETE FROM users WHERE id = ?", (user_id,))
            conn.commit()
            return cur.rowcount > 0


class CategoryDAO:
    def create(self, cat: Category) -> int:
        with get_connection() as conn:
            cur = conn.execute(
                "INSERT INTO categories (name, thumbnail) VALUES (?, ?)",
                (cat.name, cat.thumbnail),
            )
            conn.commit()
            return cur.lastrowid

    def get_all(self) -> List[Category]:
        with get_connection() as conn:
            rows = conn.execute("SELECT id, name, thumbnail FROM categories").fetchall()
            return [Category(**dict(r)) for r in rows]

    def get_by_id(self, cat_id: int) -> Optional[Category]:
        with get_connection() as conn:
            row = conn.execute(
                "SELECT id, name, thumbnail FROM categories WHERE id = ?", (cat_id,)
            ).fetchone()
            return Category(**dict(row)) if row else None

    def update(self, cat: Category) -> bool:
        with get_connection() as conn:
            cur = conn.execute(
                "UPDATE categories SET name = ?, thumbnail = ? WHERE id = ?",
                (cat.name, cat.thumbnail, cat.id),
            )
            conn.commit()
            return cur.rowcount > 0

    def delete(self, cat_id: int) -> bool:
        with get_connection() as conn:
            cur = conn.execute("DELETE FROM categories WHERE id = ?", (cat_id,))
            conn.commit()
            return cur.rowcount > 0


class ProductDAO:
    def create(self, p: Product) -> int:
        with get_connection() as conn:
            cur = conn.execute(
                """INSERT INTO products (name, description, price, quantity, view, category_id)
                   VALUES (?, ?, ?, ?, ?, ?)""",
                (p.name, p.description, p.price, p.quantity, p.view, p.category_id),
            )
            conn.commit()
            return cur.lastrowid

    def get_all(self) -> List[Product]:
        with get_connection() as conn:
            rows = conn.execute(
                """SELECT id, name, description, price, quantity, view, category_id, created_at
                   FROM products ORDER BY id DESC"""
            ).fetchall()
            return [Product(**dict(r)) for r in rows]

    def get_by_id(self, product_id: int) -> Optional[Product]:
        with get_connection() as conn:
            row = conn.execute(
                """SELECT id, name, description, price, quantity, view, category_id, created_at
                   FROM products WHERE id = ?""",
                (product_id,),
            ).fetchone()
            return Product(**dict(row)) if row else None

    def update(self, p: Product) -> bool:
        with get_connection() as conn:
            cur = conn.execute(
                """UPDATE products
                   SET name = ?, description = ?, price = ?, quantity = ?, view = ?, category_id = ?
                   WHERE id = ?""",
                (p.name, p.description, p.price, p.quantity, p.view, p.category_id, p.id),
            )
            conn.commit()
            return cur.rowcount > 0

    def delete(self, product_id: int) -> bool:
        with get_connection() as conn:
            cur = conn.execute("DELETE FROM products WHERE id = ?", (product_id,))
            conn.commit()
            return cur.rowcount > 0


class OrderDAO:
    def create(self, order: Order) -> int:
        with get_connection() as conn:
            cur = conn.execute(
                "INSERT INTO orders (code, status, user_id) VALUES (?, ?, ?)",
                (order.code, order.status, order.user_id),
            )
            conn.commit()
            return cur.lastrowid

    def get_all(self) -> List[Order]:
        with get_connection() as conn:
            rows = conn.execute(
                "SELECT id, code, status, user_id, created_at FROM orders ORDER BY id DESC"
            ).fetchall()
            return [Order(**dict(r)) for r in rows]

    def update_status(self, order_id: int, status: str) -> bool:
        with get_connection() as conn:
            cur = conn.execute(
                "UPDATE orders SET status = ? WHERE id = ?", (status, order_id)
            )
            conn.commit()
            return cur.rowcount > 0

    def delete(self, order_id: int) -> bool:
        with get_connection() as conn:
            cur = conn.execute("DELETE FROM orders WHERE id = ?", (order_id,))
            conn.commit()
            return cur.rowcount > 0


class OrderItemDAO:
    def create(self, item: OrderItem) -> int:
        with get_connection() as conn:
            cur = conn.execute(
                "INSERT INTO order_items (quantity, price, order_id, product_id) VALUES (?, ?, ?, ?)",
                (item.quantity, item.price, item.order_id, item.product_id),
            )
            conn.commit()
            return cur.lastrowid

    def get_by_order(self, order_id: int) -> List[OrderItem]:
        with get_connection() as conn:
            rows = conn.execute(
                "SELECT id, quantity, price, order_id, product_id FROM order_items WHERE order_id = ?",
                (order_id,),
            ).fetchall()
            return [OrderItem(**dict(r)) for r in rows]

    def delete(self, item_id: int) -> bool:
        with get_connection() as conn:
            cur = conn.execute("DELETE FROM order_items WHERE id = ?", (item_id,))
            conn.commit()
            return cur.rowcount > 0
