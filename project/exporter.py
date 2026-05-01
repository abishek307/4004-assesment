import pandas as pd
import sqlite3

conn = sqlite3.connect("logistics.db")

def export_shipments():
    df = pd.read_sql_query("SELECT * FROM Shipment", conn)
    df.to_csv("shipments.csv", index=False)
    print("Exported shipments.csv")