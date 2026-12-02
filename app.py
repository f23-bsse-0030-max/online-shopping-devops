import os
import psycopg2
from flask import Flask, render_template, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "shopping-secret-key"

products = [
    {"id": 1, "name": "Laptop", "price": 85000, "emoji": "??"},
    {"id": 2, "name": "Smartphone", "price": 45000, "emoji": "??"},
    {"id": 3, "name": "Headphones", "price": 5000, "emoji": "??"},
    {"id": 4, "name": "Smart Watch", "price": 8000, "emoji": "?"}
]

def save_cart_event(product_id):
    db_host = os.getenv("DB_HOST")
    if not db_host:
        return

    connection = psycopg2.connect(
        host=db_host,
        database=os.getenv("DB_NAME", "shopping"),
        user=os.getenv("DB_USER", "shopuser"),
        password=os.getenv("DB_PASSWORD", "shop123")
    )

    try:
        with connection:
            with connection.cursor() as cursor:
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS cart_events (
                        id SERIAL PRIMARY KEY,
                        product_id INTEGER NOT NULL,
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    )
                """)
                cursor.execute(
                    "INSERT INTO cart_events (product_id) VALUES (%s)",
                    (product_id,)
                )
    finally:
        connection.close()

@app.route("/")
def home():
    cart = session.get("cart", [])
    return render_template("index.html", products=products, cart_count=len(cart))

@app.route("/add/<int:product_id>")
def add_to_cart(product_id):
    if product_id in [p["id"] for p in products]:
        save_cart_event(product_id)
        cart = session.get("cart", [])
        cart.append(product_id)
        session["cart"] = cart
    return redirect(url_for("home"))

@app.route("/cart")
def view_cart():
    cart = session.get("cart", [])
    items = [p for p in products if p["id"] in cart]
    total = sum(p["price"] * cart.count(p["id"]) for p in items)
    return render_template("cart.html", items=items, cart=cart, total=total)

@app.route("/clear")
def clear_cart():
    session["cart"] = []
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
