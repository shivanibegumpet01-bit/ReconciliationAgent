import csv,random
random.seed(42)

vendors = ['Acme Corp','Globex', 'Initech','Umbrella Ltd','Hooli']

inv, txn = [],[]
for i in range(1,61):
    v = random.choice(vendors)
    amt = round(random.uniform(500, 9000),2)
    d = f"2026-0{random.randint(1,9)}- {random.randint(10,28)}"
    inv_id = f"INV -{1000+i}"
    inv.append([inv_id, v, amt, d])
    r = random.random()

    if r < 0.8:
        txn.append([f"TXN -{5000+i}", inv_id, v, amt,d])
    elif r < 0.9:
        txn.append([f"TXN -{5000+i}",inv_id,v, round(amt*0.95,2),d])

for name,rows, head in [
    ("invoices",inv, ["invoice_id","vendor","amount","date"]),
    ("transactions",txn,["txn_id","invoice_id","vendor","amount","date"])]:
    with open(f"data/{name}.csv","w", newline = "") as f:
        w = csv.writer(f)
        w.writerow(head)
        w.writerows(rows)

terms = {"Acme Corp" : ("Net 30","2%"),
         "Globex" :("Net 45","1.5%"),
         "Initech": ("Net 15","3%"),
         "Umbrella Ltd":("Net 60","1%"),
         "Hooli":("Net 30","2.5%") }

for v,(net,fee) in terms.items():
    with open(f"data/contract-{v.split()[0].lower()}.txt","w") as f:
        f.write(f"Vendor Agreement: {v}\nPayment terms: {net}.\n"
                f"Late payment fee:{fee} per month.\n"
                f"Disputes must be raised within 14 days of invoice.\n")
