from db import init_db
from models import User, Category, Product, Order, OrderItem
from dao import UserDAO, CategoryDAO, ProductDAO, OrderDAO, OrderItemDAO

if __name__ == "__main__":
    init_db()
    user_dao = UserDAO()
    cat_dao = CategoryDAO()
    prod_dao = ProductDAO()
    order_dao = OrderDAO()
    item_dao = OrderItemDAO()

    uid = user_dao.create(User(None, "demo@eshop.vn", "123456", "admin"))
    cid = cat_dao.create(Category(None, "Laptop", "laptop.png"))
    pid = prod_dao.create(Product(None, "Laptop ABC", 15000000, 10, 0, "Demo", cid))
    oid = order_dao.create(Order(None, "ORD-001", uid, "paid"))
    item_dao.create(OrderItem(None, oid, pid, 1, 15000000))

    print("Users:", user_dao.get_all())
    print("Categories:", cat_dao.get_all())
    print("Products:", prod_dao.get_all())
    print("Orders:", order_dao.get_all())
    print("Order items:", item_dao.get_by_order(oid))
