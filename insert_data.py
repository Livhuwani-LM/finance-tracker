import sqlite3

conn = sqlite3.connect("finance.db")
cursor = conn.cursor()

# Add categories
categories = ["Food", "Transport", "Rent", "Entertainment", "Salary", "Utilities"]
for cat in categories:
    cursor.execute("INSERT INTO categories (name) VALUES (?)", (cat,))

# Add accounts
accounts = [("Cheque Account", 5000), ("Savings Account", 120000)]
for name, balance in accounts:
    cursor.execute("INSERT INTO accounts (name, balance) VALUES (?, ?)", (name, balance))

# Add transactions
transactions = [
    ("2025-05-01", "Monthly Salary",    43000, "income",  5, 1),
    ("2025-05-02", "Grocery Shopping",    3000, "expense", 1, 1),
    ("2025-05-03", "petrol to work",        800, "expense", 2, 1),
    ("2025-05-05", "Netflix",             199, "expense", 4, 1),
    ("2025-05-07", "Electricity bill",    650, "expense", 6, 1),
    ("2025-05-10", "Grocery Shopping",    560, "expense", 1, 1),
    ("2025-05-15", "Rent",               6900, "expense", 3, 1),
    ("2025-05-22", "Petrol",              400, "expense", 2, 1),
    ("2025-05-25", "Dinner out",          500, "expense", 4, 1),
]
cursor.executemany("""
    INSERT INTO transactions (date, description, amount, type, category_id, account_id)
    VALUES (?, ?, ?, ?, ?, ?)
""", transactions)

conn.commit()
conn.close()
print("Sample data inserted!")