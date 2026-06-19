🧾 Channel ERP & RTM Dashboard

零售渠道管理与 RTM 营收看板 — A lightweight Flask + SQLite ERP-style system for retail Route-to-Market (RTM) channel management, inspired by Apple's Greater China retail finance workflow.

🌐 项目背景 / Background

In retail finance — especially Route-to-Market (RTM) Finance at consumer electronics brands — three things matter every single day:

Who are the channel partners? (旗舰店 / 经销商 / 电商 / 教育代理 …)
What SKUs flow through them? (iPhone / iPad / Mac / accessories …)
How much revenue does each channel generate? (按渠道、按 SKU、按时间汇总)

This project models all three with the smallest possible footprint (one Python file, ~120 lines, zero front-end framework), so the whole flow can be reasoned about end-to-end:

plaintext
1
2
3
4
Channel Partner ──┐
                  ├── Channel Order ──► Revenue Aggregation ──► KPI Dashboard
SKU ──────────────┘



🚀 Features / 功能

👥 Channel Partner CRUD — Manage retail/online/education channels
📦 SKU CRUD — Track product line, inventory & unit price
🧾 Channel Order Booking — Bind orders to specific channels
📊 Real-time KPI Dashboard — Auto-aggregated channel count / SKU count / order count / total revenue
🌱 One-click Seed Data — /seed_data loads 5 partners + 6 Apple SKUs + 12 orders for demo
💾 SQLite + SQLAlchemy ORM — Pure Python, zero external DB dependency

🛠️ Tech Stack / 技术栈

表格
Layer	Choice	Why
Language	Python 3	Universal & readable
Web framework	Flask 3	Microframework, route-driven, easy to reason about
ORM	Flask-SQLAlchemy	Declarative models, migration-friendly
Database	SQLite	Zero-setup, file-based, perfect for prototyping
Visualization	Matplotlib	Renders the dashboard analytics chart

🧩 Architecture / 架构

plaintext
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
┌─────────────────────────────────────────┐
│           Browser / curl client          │
└────────────────┬────────────────────────┘
                 │ HTTP
┌────────────────▼────────────────────────┐
│  Flask Routes (8 endpoints)             │
│   • /add_customer       /customers      │
│   • /add_product        /products       │
│   • /create_bill        /bills          │
│   • /seed_data          /dashboard      │
└────────────────┬────────────────────────┘
                 │
┌────────────────▼────────────────────────┐
│  SQLAlchemy ORM Layer                   │
│   • Customer (channel partner)          │
│   • Product  (SKU)                      │
│   • Bill     (channel order)            │
└────────────────┬────────────────────────┘
                 │
┌────────────────▼────────────────────────┐
│  SQLite (instance/inventory.db)         │
└─────────────────────────────────────────┘



📐 Data Model / 数据模型

表格
Entity (Code)	Domain Mapping (RTM)	Fields
Customer	Channel Partner 渠道商	id, name
Product	SKU 产品	id, name, quantity, price
Bill	Channel Order 渠道订单	id, customer_id (FK), total_amount

Foreign key: Bill.customer_id → Customer.id enables per-channel revenue aggregation.

⚙️ How to Run / 如何运行

1. Clone the repository

bash
1
2
3
git clone https://github.com/ayj516/channel-erp-dashboard.git
cd channel-erp-dashboard



2. Install dependencies

bash
1
2
pip install -r requirements.txt



3. Run the Flask app

bash
1
2
python app.py



4. Open browser & load demo data

Visit http://127.0.0.1:5000/seed_data to one-click load Apple-RTM-themed sample data
Then visit http://127.0.0.1:5000/dashboard to see the KPIs

Manual operation endpoints

plaintext
1
2
3
4
5
6
7
8
GET /add_customer/<name>                       — add a channel partner
GET /add_product/<name>/<qty>/<price>          — add an SKU
GET /create_bill/<customer_id>/<amount>        — book a channel order
GET /customers     — list all partners
GET /products      — list all SKUs
GET /bills         — list all orders
GET /dashboard     — KPI summary



📸 Project Screenshots / 项目截图

🏠 Home page

🌱 Seed sample data (Apple-RTM themed)

👥 Channel Partners

📦 SKUs

🧾 Channel Orders

📊 KPI Dashboard (live route output)

📈 Revenue Analytics (matplotlib)

🎯 KPI Card (executive summary)

🧠 Key Design Decisions / 关键设计权衡

Single-file architecture — All models, routes and the dashboard fit in one app.py. Trade-off: no templates/ separation, but the whole codebase fits on one screen, which is the point for an MVP.
GET-based mutations — /add_customer/<name> uses path parameters instead of POST forms. Trade-off: not REST-conformant, but it makes manual testing trivial via the browser address bar. V2 will migrate to POST + Bootstrap forms.
One-click seeding — /seed_data clears & repopulates the DB to make demos reproducible. Idempotent and safe to call multiple times.
No front-end framework — Returns raw HTML strings. Trade-off: ugly UI, but zero build pipeline.

🚀 Future Enhancements / 后续规划

 Migrate GET mutations to POST with Jinja2 templates and Bootstrap UI
 Add date dimension to Bill for time-series analysis (monthly / QoQ / YoY)
 Add channel-type categorization (Direct / E-commerce / Education / OEM)
 Add rebate calculation engine — core RTM Finance logic: rebate % × volume × tier
 Add user authentication for multi-finance-analyst access
 Containerize with Docker for one-command deployment
 Migrate to PostgreSQL for production scale

📂 Project Structure / 项目结构

plaintext
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
channel-erp-dashboard/
├── app.py                  # Main Flask application (~120 lines, all logic)
├── requirements.txt        # Python dependencies
├── instance/               # SQLite DB file (auto-generated on first run)
│   └── inventory.db
├── screenshots/            # Demo screenshots
│   ├── 01_home.png
│   ├── 02_seed.png
│   ├── 03_customers.png
│   ├── 04_products.png
│   ├── 05_bills.png
│   ├── 06_dashboard.png
│   ├── 07_dashboard_chart.png
│   └── 08_kpi_card.png
└── README.md               # This file



📜 Credits & License / 致谢

This project is forked and adapted from the open-source mini-erp-inventory-billing by Apurva Bhoyar (MIT-licensed concept).

Adaptations in this fork:

Domain remapped from generic billing → Apple Greater China RTM channel finance
Currency: ₹ (INR) → ¥ (CNY)
Added /seed_data route with Apple-themed demo data
Added analytics screenshots with revenue-by-channel pie & bar charts
README rewritten end-to-end

Released under the MIT License in line with the upstream project.

👨‍💻 Author / 作者

ayj — Software Engineering, 新疆师范大学 (Xinjiang Normal University)

Aspiring data & finance analyst | Interested in retail business modeling

GitHub: @ayj516

⭐ If this project helps you understand a minimal Flask + SQLite finance dashboard, star it on GitHub — it really helps!
