"""
Channel ERP & RTM Dashboard
============================
A lightweight Flask + SQLite ERP-style system for retail channel management,
inspired by Apple's Route-to-Market (RTM) Finance workflow.

Manages: Channel Partners (渠道商) | SKUs (产品) | Channel Orders (订单) | Real-time Dashboard.

Forked & adapted from: https://github.com/bhoyarapurva23399/mini-erp-inventory-billing
Changes vs original:
  1. Currency switched from ₹ (INR) to ¥ (CNY)
  2. Added /seed_data route to one-click load Apple-RTM-themed sample data
  3. README rewritten to map each entity onto channel finance domain
  4. All business logic kept intact for reproducibility
"""
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///inventory.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)


# ---------------- MODELS ----------------
class Customer(db.Model):
    """渠道商 / Channel Partner"""
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)


class Product(db.Model):
    """SKU / 产品"""
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    price = db.Column(db.Float, nullable=False)


class Bill(db.Model):
    """渠道订单 / Channel Order"""
    id = db.Column(db.Integer, primary_key=True)
    customer_id = db.Column(db.Integer, db.ForeignKey('customer.id'), nullable=False)
    total_amount = db.Column(db.Float, nullable=False)


# ---------------- ROUTES ----------------
@app.route('/')
def home():
    return """
    <h2>🧾 Channel ERP &amp; RTM Dashboard</h2>
    <p>Endpoints:</p>
    <ul>
      <li><a href="/seed_data">/seed_data</a> — One-click load sample data (run this first)</li>
      <li><a href="/customers">/customers</a> — List all channel partners</li>
      <li><a href="/products">/products</a> — List all SKUs</li>
      <li><a href="/bills">/bills</a> — List all channel orders</li>
      <li><a href="/dashboard">/dashboard</a> — KPI summary</li>
    </ul>
    <p>Manual ops: <code>/add_customer/&lt;name&gt;</code>, <code>/add_product/&lt;name&gt;/&lt;qty&gt;/&lt;price&gt;</code>, <code>/create_bill/&lt;customer_id&gt;/&lt;amount&gt;</code></p>
    """


# ---- CUSTOMER ROUTES ----
@app.route('/add_customer/<name>')
def add_customer(name):
    new_customer = Customer(name=name)
    db.session.add(new_customer)
    db.session.commit()
    return f"Customer '{name}' added successfully!"


@app.route('/customers')
def get_customers():
    customers = Customer.query.all()
    customer_list = [f"ID: {c.id} | Name: {c.name}" for c in customers]
    return "<h3>👥 Channel Partners</h3>" + "<br>".join(customer_list) if customer_list else "<h3>👥 Channel Partners</h3><p>No data yet. Visit <a href='/seed_data'>/seed_data</a> first.</p>"


# ---- PRODUCT ROUTES ----
@app.route('/add_product/<name>/<int:quantity>/<float:price>')
def add_product(name, quantity, price):
    new_product = Product(name=name, quantity=quantity, price=price)
    db.session.add(new_product)
    db.session.commit()
    return f"Product {name} added successfully with quantity {quantity} and price ¥{price}!"


@app.route('/products')
def get_products():
    products = Product.query.all()
    product_list = [f"{p.name} | Qty: {p.quantity} | Price: ¥{p.price}" for p in products]
    return "<h3>📦 SKUs</h3>" + "<br>".join(product_list) if product_list else "<h3>📦 SKUs</h3><p>No data yet. Visit <a href='/seed_data'>/seed_data</a> first.</p>"


# ---- BILL ROUTES ----
@app.route('/create_bill/<int:customer_id>/<float:amount>')
def create_bill(customer_id, amount):
    new_bill = Bill(customer_id=customer_id, total_amount=amount)
    db.session.add(new_bill)
    db.session.commit()
    return f"Bill of ¥{amount} created for Customer ID {customer_id}!"


@app.route('/bills')
def get_bills():
    bills = Bill.query.all()
    bill_list = [f"Bill ID: {b.id} | Customer ID: {b.customer_id} | Amount: ¥{b.total_amount}" for b in bills]
    return "<h3>🧾 Channel Orders</h3>" + "<br>".join(bill_list) if bill_list else "<h3>🧾 Channel Orders</h3><p>No data yet. Visit <a href='/seed_data'>/seed_data</a> first.</p>"


# ---- DASHBOARD ----
@app.route('/dashboard')
def dashboard():
    total_customers = Customer.query.count()
    total_products = Product.query.count()
    total_bills = Bill.query.count()
    total_revenue = db.session.query(db.func.sum(Bill.total_amount)).scalar() or 0
    return f"""
    <h2>📊 Channel RTM Dashboard</h2>
    <p>Total Channel Partners: <b>{total_customers}</b></p>
    <p>Total SKUs: <b>{total_products}</b></p>
    <p>Total Orders: <b>{total_bills}</b></p>
    <p>Total Revenue: <b>¥{total_revenue:,.2f}</b></p>
    """


# ---- SEED DATA (Apple RTM themed) ----
@app.route('/seed_data')
def seed_data():
    """One-click loader: 5 channel partners + 6 Apple SKUs + 12 channel orders."""
    # idempotent: clear existing data
    Bill.query.delete()
    Customer.query.delete()
    Product.query.delete()
    db.session.commit()

    # Channel Partners (Apple-style RTM)
    partners = [
        Customer(name="Apple Store 三里屯"),
        Customer(name="京东自营 Apple 旗舰店"),
        Customer(name="天猫 Apple 官方旗舰店"),
        Customer(name="苏宁易购 苹果授权专营"),
        Customer(name="教育行业代理商-华师大"),
    ]
    db.session.add_all(partners)

    # SKUs
    skus = [
        Product(name="iPhone 15 Pro 256G", quantity=120, price=8999.00),
        Product(name="iPhone 15 128G",     quantity=200, price=5999.00),
        Product(name="iPad Pro 11 M4",     quantity=80,  price=8999.00),
        Product(name="iPad Air 11 M2",     quantity=150, price=4799.00),
        Product(name="MacBook Air M3 13",  quantity=60,  price=9499.00),
        Product(name="AirPods Pro 2",      quantity=300, price=1899.00),
    ]
    db.session.add_all(skus)
    db.session.commit()

    # Channel Orders (12 orders across 5 partners)
    orders = [
        Bill(customer_id=1, total_amount=89990.00),   # Apple Store 三里屯 — 10x iPhone 15 Pro
        Bill(customer_id=1, total_amount=53991.00),   # Apple Store 三里屯 — 9x iPhone 15
        Bill(customer_id=2, total_amount=179980.00),  # 京东自营 — 20x iPhone 15 Pro
        Bill(customer_id=2, total_amount=44990.00),   # 京东自营 — 5x iPad Pro
        Bill(customer_id=2, total_amount=18990.00),   # 京东自营 — 10x AirPods Pro 2
        Bill(customer_id=3, total_amount=119980.00),  # 天猫 Apple — 20x iPad Air
        Bill(customer_id=3, total_amount=94990.00),   # 天猫 Apple — 10x MacBook Air M3
        Bill(customer_id=3, total_amount=37980.00),   # 天猫 Apple — 20x AirPods Pro 2
        Bill(customer_id=4, total_amount=29995.00),   # 苏宁易购 — 5x iPhone 15
        Bill(customer_id=4, total_amount=23995.00),   # 苏宁易购 — 5x iPad Air
        Bill(customer_id=5, total_amount=56994.00),   # 教育代理 — 6x MacBook Air M3
        Bill(customer_id=5, total_amount=23995.00),   # 教育代理 — 5x iPad Air
    ]
    db.session.add_all(orders)
    db.session.commit()

    return f"""
    <h2>✅ Sample Data Loaded</h2>
    <p>Loaded {len(partners)} channel partners, {len(skus)} SKUs, {len(orders)} orders.</p>
    <p>Now visit:</p>
    <ul>
      <li><a href="/dashboard">/dashboard</a></li>
      <li><a href="/customers">/customers</a></li>
      <li><a href="/products">/products</a></li>
      <li><a href="/bills">/bills</a></li>
    </ul>
    """


# ---------------- RUN ----------------
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(host='0.0.0.0', port=5000, debug=False)
