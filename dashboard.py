import sqlite3

conn = sqlite3.connect("finance.db")
cursor = conn.cursor()

# Get income vs expenses
cursor.execute("SELECT type, SUM(amount) FROM transactions GROUP BY type")
totals = {row[0]: row[1] for row in cursor.fetchall()}
income = totals.get("income", 0)
expenses = totals.get("expense", 0)
savings = income - expenses

# Get spending by category
cursor.execute("""
    SELECT categories.name, SUM(transactions.amount) as total
    FROM transactions
    JOIN categories ON transactions.category_id = categories.id
    WHERE transactions.type = 'expense'
    GROUP BY categories.name
    ORDER BY total DESC
""")
categories = cursor.fetchall()

# Get all transactions
cursor.execute("""
    SELECT date, description, amount, type, categories.name
    FROM transactions
    JOIN categories ON transactions.category_id = categories.id
    ORDER BY date DESC
""")
transactions = cursor.fetchall()
conn.close()

# Build category bars HTML
cat_html = ""
max_amt = categories[0][1] if categories else 1
colors = ["#e74c3c","#e67e22","#f1c40f","#2ecc71","#3498db","#9b59b6"]
for i, (name, total) in enumerate(categories):
    width = int((total / max_amt) * 100)
    color = colors[i % len(colors)]
    cat_html += f"""
    <div class="cat-row">
        <span class="cat-name">{name}</span>
        <div class="bar-bg">
            <div class="bar" style="width:{width}%;background:{color}"></div>
        </div>
        <span class="cat-amt">R{total:,.2f}</span>
    </div>"""

# Build transactions table HTML
tx_html = ""
for date, desc, amt, tx_type, cat in transactions:
    color = "#2ecc71" if tx_type == "income" else "#e74c3c"
    sign = "+" if tx_type == "income" else "-"
    tx_html += f"""
    <tr>
        <td>{date}</td>
        <td>{desc}</td>
        <td>{cat}</td>
        <td style="color:{color};font-weight:bold">{sign}R{amt:,.2f}</td>
    </tr>"""

html = f"""<!DOCTYPE html>
<html>
<head>
    <title>Finance Dashboard</title>
    <style>
        * {{ margin:0; padding:0; box-sizing:border-box; }}
        body {{ font-family: Arial, sans-serif; background:#f0f2f5; padding:30px; }}
        h1 {{ color:#2c3e50; margin-bottom:24px; }}
        .cards {{ display:flex; gap:20px; margin-bottom:30px; }}
        .card {{ background:white; border-radius:12px; padding:24px; flex:1; box-shadow:0 2px 8px rgba(0,0,0,0.08); }}
        .card h3 {{ color:#888; font-size:14px; margin-bottom:8px; }}
        .card .amount {{ font-size:28px; font-weight:bold; }}
        .income {{ color:#2ecc71; }}
        .expense {{ color:#e74c3c; }}
        .savings {{ color:#3498db; }}
        .section {{ background:white; border-radius:12px; padding:24px; margin-bottom:24px; box-shadow:0 2px 8px rgba(0,0,0,0.08); }}
        .section h2 {{ color:#2c3e50; margin-bottom:20px; }}
        .cat-row {{ display:flex; align-items:center; margin-bottom:14px; gap:12px; }}
        .cat-name {{ width:120px; font-size:14px; color:#555; }}
        .bar-bg {{ flex:1; background:#f0f2f5; border-radius:6px; height:20px; }}
        .bar {{ height:20px; border-radius:6px; transition:width 0.3s; }}
        .cat-amt {{ width:100px; text-align:right; font-size:14px; font-weight:bold; color:#2c3e50; }}
        table {{ width:100%; border-collapse:collapse; }}
        th {{ text-align:left; padding:12px; background:#f8f9fa; color:#888; font-size:13px; }}
        td {{ padding:12px; border-bottom:1px solid #f0f2f5; font-size:14px; }}
        tr:hover td {{ background:#fafafa; }}
    </style>
</head>
<body>
    <h1>💰 Finance Dashboard</h1>
    <div class="cards">
        <div class="card">
            <h3>TOTAL INCOME</h3>
            <div class="amount income">R{income:,.2f}</div>
        </div>
        <div class="card">
            <h3>TOTAL EXPENSES</h3>
            <div class="amount expense">R{expenses:,.2f}</div>
        </div>
        <div class="card">
            <h3>SAVINGS</h3>
            <div class="amount savings">R{savings:,.2f}</div>
        </div>
    </div>
    <div class="section">
        <h2>📊 Spending by Category</h2>
        {cat_html}
    </div>
    <div class="section">
        <h2>📋 All Transactions</h2>
        <table>
            <tr><th>Date</th><th>Description</th><th>Category</th><th>Amount</th></tr>
            {tx_html}
        </table>
    </div>
</body>
</html>"""

with open("dashboard.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Dashboard created! Opening in browser...")
import webbrowser, os
webbrowser.open("file://" + os.path.abspath("dashboard.html"))