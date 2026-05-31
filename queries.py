import sqlite3

conn = sqlite3.connect("finance.db")
cursor = conn.cursor()

print("\n--- Total Income vs Expenses ---")
cursor.execute("""
    SELECT type, SUM(amount) as total
    FROM transactions
    GROUP BY type
""")
for row in cursor.fetchall():
    print(f"  {row[0]}: R{row[1]:,.2f}")

print("\n--- Spending by Category ---")
cursor.execute("""
    SELECT categories.name, SUM(transactions.amount) as total
    FROM transactions
    JOIN categories ON transactions.category_id = categories.id
    WHERE transactions.type = 'expense'
    GROUP BY categories.name
    ORDER BY total DESC
""")
for row in cursor.fetchall():
    print(f"  {row[0]}: R{row[1]:,.2f}")

print("\n--- All Transactions ---")
cursor.execute("""
    SELECT date, description, amount, type
    FROM transactions
    ORDER BY date
""")
for row in cursor.fetchall():
    print(f"  {row[0]} | {row[1]:<25} | R{row[2]:>8,.2f} | {row[3]}")

conn.close()