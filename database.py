
import sqlite3


# Connect to database
def connect_db():
    return sqlite3.connect("orders.db")


# Create database and tables
def init_db():

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            order_id TEXT PRIMARY KEY,
            customer_name TEXT,
            product_name TEXT,
            order_status TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_message TEXT,
            bot_response TEXT
        )
    """)

    sample_orders = [
        ("ORD101", "Arun", "Laptop", "Shipped"),
        ("ORD102", "Priya", "Mobile", "Delivered"),
        ("ORD103", "Kumar", "Headphones", "Processing"),
        ("ORD104", "Divya", "Keyboard", "Out for Delivery")
    ]

    cursor.executemany("""
        INSERT OR IGNORE INTO orders
        VALUES (?, ?, ?, ?)
    """, sample_orders)

    connection.commit()
    connection.close()


# Get one order status
def get_order_status(order_id):

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM orders WHERE order_id = ?",
        (order_id.upper(),)
    )

    order = cursor.fetchone()
    connection.close()

    if order:
        return (
            "Order ID: " + order[0] +
            "\nCustomer: " + order[1] +
            "\nProduct: " + order[2] +
            "\nStatus: " + order[3]
        )

    return "Sorry, this order ID was not found."


# Get all orders
def get_all_orders():

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM orders")
    orders = cursor.fetchall()

    connection.close()

    return orders


# Save chat messages
def save_chat(user_message, bot_response):

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO chat_history (user_message, bot_response)
        VALUES (?, ?)
    """, (user_message, bot_response))

    connection.commit()
    connection.close()


# Get chat history
def get_chat_history():

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM chat_history")
    chats = cursor.fetchall()

    connection.close()

    return chats


if __name__ == "__main__":
    init_db()
    print("Database created successfully!")
