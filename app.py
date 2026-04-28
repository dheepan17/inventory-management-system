from flask import Flask, render_template, request, redirect, session
from db import get_connection

app = Flask(__name__)
app.secret_key = "inventory_secret"


# ---------------- LOGIN PAGE ----------------

@app.route("/")
def login():
    return render_template("login.html")


@app.route("/login", methods=["POST"])
def login_user():

    username = request.form["username"]
    password = request.form["password"]

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
"SELECT * FROM Users WHERE Username=? AND PasswordHash=?",
(username, password)
)
    user = cursor.fetchone()

    if user:
        session["user"] = username
        return redirect("/dashboard")
    else:
        return render_template("login.html", error="Invalid Login")


# ---------------- DASHBOARD ----------------

@app.route("/dashboard")
def dashboard():

    conn = get_connection()
    cursor = conn.cursor()

    # KPI metrics
    cursor.execute("SELECT COUNT(*) FROM Products")
    total_products = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM Categories")
    total_categories = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM Products WHERE StockQuantity < 10")
    low_stock = cursor.fetchone()[0]

    # Chart Data (Product vs Stock)

    cursor.execute("""
    SELECT ProductName, StockQuantity
    FROM Products
    """)

    data = cursor.fetchall()

    product_names = [row.ProductName for row in data]
    stock_values = [row.StockQuantity for row in data]

    return render_template(
        "dashboard.html",
        total_products=total_products,
        total_categories=total_categories,
        low_stock=low_stock,
        product_names=product_names,
        stock_values=stock_values
    )


# ---------------- PRODUCTS PAGE ----------------

@app.route("/products")
def products():

    if "user" not in session:
        return redirect("/")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT p.ProductID,
           p.ProductName,
           c.category_name,
           p.Price,
           p.StockQuantity
    FROM Products p
    JOIN Categories c
    ON p.Category = c.category_name
    """)

    products = cursor.fetchall()

    cursor.execute("SELECT * FROM Categories")
    categories = cursor.fetchall()

    return render_template(
        "products.html",
        products=products,
        categories=categories
    )

# ---------------- SUPPLIERS PAGE ----------------

@app.route("/suppliers")
def suppliers():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM Suppliers")

    suppliers = cursor.fetchall()

    return render_template(
        "suppliers.html",
        suppliers=suppliers
    )

# ---------------- ADD SUPPLIER ----------------

@app.route("/add_supplier", methods=["POST"])
def add_supplier():

    name = request.form["name"]
    phone = request.form["phone"]
    address = request.form["address"]

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO Suppliers (SupplierName, Phone, Address)
    VALUES (?, ?, ?)
    """,(name,phone,address))

    conn.commit()

    return redirect("/suppliers")

# ---------------- DELETE SUPPLIER ----------------

@app.route("/delete_supplier/<int:id>")
def delete_supplier(id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM Suppliers WHERE SupplierID=?", id)

    conn.commit()

    return redirect("/suppliers")

# ---------------- ADD PRODUCT ----------------

@app.route("/add_product", methods=["POST"])
def add_product():

    if "user" not in session:
        return redirect("/")

    name = request.form["name"]
    category = request.form["category"]
    price = request.form["price"]
    stock = request.form["stock"]

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO Products(ProductName,Category,Price,StockQuantity)
    VALUES (?,?,?,?)
    """, (name, category, price, stock))

    conn.commit()

    return redirect("/products")


# ---------------- DELETE PRODUCT ----------------

@app.route("/delete/<int:id>")
def delete_product(id):

    if "user" not in session:
        return redirect("/")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM Products WHERE ProductID=?", (id,))
    conn.commit()

    return redirect("/products")


# ---------------- SEARCH ----------------

@app.route("/search", methods=["POST"])
def search():

    if "user" not in session:
        return redirect("/")

    keyword = request.form["keyword"]

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT p.ProductID,
           p.ProductName,
           c.category_name,
           p.Price,
           p.StockQuantity
    FROM Products p
    JOIN Categories c
    ON p.Category = c.category_name
    WHERE p.ProductName LIKE ?
    """, ('%' + keyword + '%',))

    products = cursor.fetchall()

    cursor.execute("SELECT * FROM Categories")
    categories = cursor.fetchall()

    return render_template(
        "products.html",
        products=products,
        categories=categories
    )

@app.route("/transactions")
def transactions():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT t.TransactionID,
           p.ProductName,
           t.TransactionType,
           t.Quantity,
           t.TransactionDate
    FROM StockTransactions t
    JOIN Products p
    ON t.ProductID = p.ProductID
    ORDER BY t.TransactionDate DESC
    """)

    transactions = cursor.fetchall()

    cursor.execute("SELECT ProductID, ProductName FROM Products")

    products = cursor.fetchall()

    return render_template(
        "transactions.html",
        transactions=transactions,
        products=products
    )

@app.route("/add_transaction", methods=["POST"])
def add_transaction():

    product_id = request.form["product"]
    t_type = request.form["type"]
    qty = int(request.form["quantity"])

    conn = get_connection()
    cursor = conn.cursor()

    # Insert transaction
    cursor.execute("""
    INSERT INTO StockTransactions(ProductID, TransactionType, Quantity)
    VALUES (?,?,?)
    """,(product_id,t_type,qty))

    # Update stock

    if t_type == "IN":

        cursor.execute("""
        UPDATE Products
        SET StockQuantity = StockQuantity + ?
        WHERE ProductID=?
        """,(qty,product_id))

    else:

        cursor.execute("""
        UPDATE Products
        SET StockQuantity = StockQuantity - ?
        WHERE ProductID=?
        """,(qty,product_id))

    conn.commit()

    return redirect("/transactions")

# ---------------- LOGOUT ----------------

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)