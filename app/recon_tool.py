import sqlite3
import pandas as pd
from sql_tool import DB

def reconcile():
    con = sqlite3.connect(DB)
    inv = pd.read_sql_query("SELECT * FROM invoices", con)
    txn = pd.read_sql_query("SELECT invoice_id, amount AS paid FROM transactions", con)
    con.close()

    m = inv.merge(txn, on = "invoice_id", how ="left")
    missing = m[m["paid"].isna()]
    mismatch = m[m["paid"].notna() & ((m["amount"] - m["paid"]).abs() > 0.1)]

    out = []
    out.append(f"Missing payments: {len(missing)}")

    for _,r in missing.iterrows():
        out.append(f" {r.invoice_id} {r.vendor} owed {r.amount}")
    out.append(f"Amount mismatches: {len(mismatch)}")

    for _,r in mismatch.iterrows():
        out.append(f" {r.invoice_id} {r.vendor} billed {r.amount}, "
                   f"paid {r.paid}, short by {round(r.amount -r.paid,2)}")
    return "\n".join(out)

if __name__ == "__main__":
    print(reconcile())