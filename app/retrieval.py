import chromadb, glob, os

client = chromadb.PersistentClient(path = "chroma_db")
col = client.get_or_create_collection("contracts")

def build_index():
    for path in glob.glob("data/contract-*.txt"):
        text = open(path, encoding = "utf-8").read()
        vendor = text.split("\n")[0].replace("Vendor Agreement:","").strip()
        col.upsert(
            ids = [os.path.basename(path)],
            documents = [text],
            metadatas = [{f"vendor":vendor}],
        )

def search_contracts(question, n= 2):
    res = col.query(query_texts = [question],n_results = n)
    return res["documents"][0]

if __name__ == "__main__":
    build_index()
    for q in ["What are Acme's payment terms?",
              "Which invoices have missing payments?",
              "Summarize everything in Acme's contract"]:
        print("Q:",q)
        print(search_contracts(q))
        print()
