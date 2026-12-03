import sqlite3
import pandas as pd

# 1. Load clean CSV into a SQLite database
df = pd.read_csv("../data/marketing_campaigns_clean.csv")
conn = sqlite3.connect("../data/marketing.db")
df.to_sql("campaigns", conn, if_exists="replace", index=False)

# 2. Run every query in queries.sql and print the results
with open("../sql/queries.sql", encoding="utf-8") as f:
    sql_text = f.read()

queries = [q.strip() for q in sql_text.split(";") if "SELECT" in q or "WITH" in q]
for i, q in enumerate(queries, 1):
    title = q.strip().splitlines()[0] if q.strip().startswith("--") else f"Query {i}"
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)
    print(pd.read_sql_query(q, conn).to_string(index=False))

conn.close()
