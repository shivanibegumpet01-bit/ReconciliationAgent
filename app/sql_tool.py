import sqlite3, re
import pandas as pd

DB = "recon.db"
def build_db():
    con = sqlite3.connect(DB)
    pd.read_csv("data/invoices.csv").to_sql(
        "invoices",con,if_exists = "replace", index = False)
    pd.read_csv("data/transactions.csv").to_sql(
        "transactions",con,if_exists = "replace", index = False) 
    con.close()
BLOCKED = re.compile(
    r"\b(insert|upadate|delete|drop|alter|create|attach|pragma)\b",re.I)

def run_sql(query):
    q = query.strip().rstrip(";")
    if not q.lower().startswith("select") or BLOCKED.search(q) or";" in q:
        return "Blocked: only single SELECT queries are allowed."
    con = sqlite3.connect(f"file:{DB}?mode = ro",uri = True)
    try:
        return pd.read_sql_query(q,con).to_string(index = False)
    except Exception as e:
        return f"SQL error:{e}"
    finally:
        con.close()

if __name__ == "__main__":
    build_db()
    print(run_sql("SELECT vendor, ROUND(SUM(amount),2) AS total "
                  "FROM invoices GROUP BY vendor"))
    print(run_sql("DROP TABLE invoices"))
    print(run_sql("SELECT i.invoice_id, i.amount,t.amount AS paid "
     "FROM invoices i JOIN transactions t "
     "ON i.invoice_id = t.invoice_id WHERE i.amount != t.amount" ))
    print(run_sql(
    "SELECT invoice_id, vendor, amount FROM invoices "
    "WHERE invoice_id NOT IN (SELECT invoice_id FROM transactions)"
   ))

    