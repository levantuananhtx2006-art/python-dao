from dataclasses import dataclass
from typing import Optional


@dataclass
class User:
    id: Optional[int]
    email: str
    password: str
    role: str = "user"


@dataclass
class Category:
    id: Optional[int]
    name: str
    thumbnail: Optional[str] = None


@dataclass
class Product:
    id: Optional[int]
    name: str
    price: float
    quantity: int = 0
    view: int = 0
    description: Optional[str] = None
    category_id: Optional[int] = None
    created_at: Optional[str] = None


@dataclass
class Order:
    id: Optional[int]
    code: str
    user_id: int
    status: str = "pending"
    created_at: Optional[str] = None


@dataclass
class OrderItem:
    id: Optional[int]
    order_id: int
    product_id: int
    quantity: int
    price: float
