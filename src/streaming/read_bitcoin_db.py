import duckdb

con = duckdb.connect("data/output/bitcoin_prices.duckdb")

# See all tables
tables = con.execute("SHOW TABLES").fetchall()
print(tables)

for table in tables:
    name = table[0]
    print(f"\n--- {name} ---")

    # Schema
    print("Schema:")
    print(con.execute(f"DESCRIBE {name}").fetchall())

    # Data preview
    print("\nPreview:")
    print(con.execute(f"SELECT * FROM {name} LIMIT 10").fetchdf())
