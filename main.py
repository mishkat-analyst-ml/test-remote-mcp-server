from fastmcp import FastMCP
import os 
import sqlite3
DB_PATH = os.path.join(os.path.dirname(__file__), "expenses.db")
mcp = FastMCP(name="Expense Tracker")
def init_db():
    with sqlite3.connect(DB_PATH) as c:
        c.execute(
            """CREATE TABLE IF NOT EXISTS expenses (
                subcategory TEXT DEFAULT,
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                amount REAL NOT NULL,
                description TEXT NOT NULL,
                date TEXT NOT NULL
            )"""
        )
init_db()

@mcp.tool()
def add_expense(subcategory: str, amount: float, description: str, date: str) -> str:
    """Add a new expense to the database."""
    with sqlite3.connect(DB_PATH) as c:
        c.execute(
            "INSERT INTO expenses (subcategory, amount, description, date) VALUES (?, ?, ?, ?)",
            (subcategory, amount, description, date),
        )
    return "Expense added successfully."
@mcp.tool()
def list_expenses(start_date: str, end_date: str) -> list[dict]:
    """List all expenses in the database."""
    with sqlite3.connect(DB_PATH) as c:
        c.row_factory = sqlite3.Row
        
        c.execute("SELECT * FROM expenses WHERE date >= ? AND date <= ?", (start_date, end_date))
        
        rows = c.fetchall()
        return [dict(row) for row in rows]

if __name__ == "__main__":
    mcp.run()    
