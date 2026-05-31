import sqlite3

conn = sqlite3.connect("finance.db")
cursor = conn.cursor()

# Income vs Expenses
cursor.execute("SELECT type, SUM(amount) FROM transactions GROUP BY type")
totals = {row[0]: row[1] for row in cursor.fetchall()}
income = totals.get("income", 0)
expenses = totals.get("expense", 0)
savings = income - expenses

print("=" * 45)
print("       MONTHLY FINANCE REPORT")
print("=" * 45)
print(f"  💰 Income:   R{income:>10,.2f}")
print(f"  💸 Expenses: R{expenses:>10,.2f}")
print(f"  💚 Savings:  R{savings:>10,.2f}")
print("=" * 45)

# Spending by category with bar chart
print("\n  📊 SPENDING BY CATEGORY\n")
cursor.execute("""
    SELECT categories.name, SUM(transactions.amount) as total
    FROM transactions
    JOIN categories ON transactions.category_id = categories.id
    WHERE transactions.type = 'expense'
    GROUP BY categories.name
    ORDER BY total DESC
""")
rows = cursor.fetchall()
max_amount = rows[0][1] if rows else 1
for name, total in rows:
    bar = "█" * int((total / max_amount) * 20)
    print(f"  {name:<15} R{total:>8,.2f}  {bar}")

print("\n" + "=" * 45)
conn.close()