import pandas as pd
import sqlite3

conn = sqlite3.connect("logistics.db")

def show_report():
    df = pd.read_sql_query("""
    SELECT Status, COUNT(*) as Total FROM Shipment GROUP BY Status
    """, conn)
    print(df)