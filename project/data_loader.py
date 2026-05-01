import sqlite3
from datetime import datetime

conn = sqlite3.connect("logistics.db")
cursor = conn.cursor()

def create_tables():
    cursor.execute("""CREATE TABLE IF NOT EXISTS Users(
        Username TEXT PRIMARY KEY,
        Password TEXT,
        Role TEXT,
        Token TEXT)""")

    cursor.execute("""CREATE TABLE IF NOT EXISTS Shipment(
        ShipmentID INTEGER PRIMARY KEY,
        OrderNumber TEXT,
        Sender TEXT,
        Receiver TEXT,
        Item TEXT,
        Status TEXT,
        CreatedAt TEXT)""")

    cursor.execute("""CREATE TABLE IF NOT EXISTS Delivery(
        DeliveryID INTEGER PRIMARY KEY AUTOINCREMENT,
        ShipmentID INTEGER,
        Driver TEXT,
        Route TEXT,
        DeliveryDate TEXT,
        Status TEXT)""")

    cursor.execute("""CREATE TABLE IF NOT EXISTS Incident(
        IncidentID INTEGER PRIMARY KEY AUTOINCREMENT,
        ShipmentID INTEGER,
        Type TEXT,
        Description TEXT,
        Date TEXT)""")

    cursor.execute("""CREATE TABLE IF NOT EXISTS Finance(
        FinanceID INTEGER PRIMARY KEY AUTOINCREMENT,
        ShipmentID INTEGER,
        Cost REAL,
        Surcharge REAL,
        Total REAL,
        PaymentStatus TEXT)""")

    cursor.execute("""CREATE TABLE IF NOT EXISTS Inventory(
        ID INTEGER PRIMARY KEY AUTOINCREMENT,
        Item TEXT,
        Qty INTEGER,
        Warehouse TEXT,
        UpdatedAt TEXT)""")

    cursor.execute("""CREATE TABLE IF NOT EXISTS WarehouseActivity(
        ActivityID INTEGER PRIMARY KEY AUTOINCREMENT,
        Item TEXT,
        Quantity INTEGER,
        ActivityType TEXT,
        Warehouse TEXT,
        Timestamp TEXT)""")

    conn.commit()

# -------- INSERT FUNCTIONS --------
def add_shipment(data):
    cursor.execute("""
    INSERT INTO Shipment VALUES (?,?,?,?,?,?,?)
    """, (*data, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
    conn.commit()

def update_delivery(data):
    cursor.execute("INSERT INTO Delivery VALUES (NULL,?,?,?,?,?)", data)
    cursor.execute("UPDATE Shipment SET Status=? WHERE ShipmentID=?",
                   (data[4], data[0]))
    conn.commit()

def add_incident(data):
    cursor.execute("INSERT INTO Incident VALUES (NULL,?,?,?,?)",
                   (*data, datetime.now().strftime("%Y-%m-%d")))
    conn.commit()

def add_finance(data):
    total = data[1] + data[2]
    cursor.execute("INSERT INTO Finance VALUES (NULL,?,?,?,?,?)",
                   (data[0], data[1], data[2], total, data[3]))
    conn.commit()

def add_inventory(data):
    cursor.execute("INSERT INTO Inventory VALUES (NULL,?,?,?,?)",
                   (*data, datetime.now().strftime("%Y-%m-%d")))
    conn.commit()

def add_activity(data):
    cursor.execute("INSERT INTO WarehouseActivity VALUES (NULL,?,?,?,?,?)",
                   (*data, datetime.now().strftime("%Y-%m-%d")))
    conn.commit()