import sqlite3


def main():
    conn = sqlite3.connect("online-shop.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS products (
            product_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            price REAL NOT NULL
        );

        """
    )
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS customers (
            customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        );
        """
    )
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS orders (
         order_id INTEGER PRIMARY KEY AUTOINCREMENT,
         customer_id INTEGER NOT NULL,
         product_id INTEGER NOT NULL,
         quantity INTEGER NOT NULL,
         order_date DATE NOT NULL,
         FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
         FOREIGN KEY (product_id) REFERENCES products(product_id)
        )
        """
    )
    conn.commit()

    while True:
        print("1. Додати товар")

        choice = input("Оберіть будь ласка дію")
        if choice == "1":
            name = input("name")
            category = input("category")
            price = float(input("price"))

            cursor.execute("INSERT INTO products (name, category, price) VALUES (?, ?, ?)", (name, category, price))
            conn.commit()
            print("tovar stvoreno")
        elif choice == "2":
            first_name = input("first name")
            last_name = input("last name")
            email = input("email")

            cursor.execute(
                "INSERT INTO customers (first_name, last_name, email) VALUES (?, ?, ?)",
                (first_name, last_name, email)
            )
            conn.commit()
            print("customer created")
        conn.close()
