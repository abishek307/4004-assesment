import sqlite3

conn = sqlite3.connect("logistics.db")
cursor = conn.cursor()

def get_shipments():
    return conn.execute("SELECT * FROM Shipment").fetchall()

def get_inventory():
    return conn.execute("SELECT * FROM Inventory").fetchall()

def get_activities():
    return conn.execute("SELECT * FROM WarehouseActivity").fetchall()

def shipment_summary():
    return conn.execute("""
    SELECT Status, COUNT(*) FROM Shipment GROUP BY Status
    """).fetchall()