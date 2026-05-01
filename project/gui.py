from tkinter import *
from tkinter import messagebox
import tkinter
from auth import login
from data_loader import *
from data_processor import *

def start_gui():

    def do_login():
         result = login(user_entry.get(), pass_entry.get())
         if result:
            messagebox.showinfo("Success", "Login OK")
            dashboard()
         else:
            messagebox.showerror("Error", "Invalid login")

    def dashboard():
        dash = Toplevel()
        dash.title("Dashboard")

        Button(dash, text="Add Shipment", command=add_shipment_ui).pack(pady=10, padx=500)
        Button(dash, text="View Shipments", command=view_shipments_ui).pack(pady=10, padx=500)
        Button(dash, text="Delivery Update", command=delivery_ui).pack(pady=10, padx=500)
        Button(dash, text="Incident Report", command=incident_ui).pack(pady=10, padx=500)
        Button(dash, text="Finance", command=finance_ui).pack(pady=10, padx=500)
        Button(dash, text="Inventory", command=inventory_ui).pack(pady=10, padx=500)
        Button(dash, text="Warehouse Activity", command=warehouse_ui).pack(pady=10, padx=500)
        Button(dash, text="Reports", command=report_ui).pack(pady=10, padx=500)

    def add_shipment_ui():
        win = Toplevel()
        fields = ["ID", "Order", "Sender", "Receiver", "Item", "Status"]
        entries = []

        for i, f in enumerate(fields):
            Label(win, text=f).grid(row=i)
            e = Entry(win)
            e.grid(row=1, column=i)
            entries.append(e)

        def save():
            add_shipment([e.get() for e in entries])
            messagebox.showinfo("Saved", "Shipment Added")

        Button(win, text="Save", command=save).grid(row=6, column=1)

    def view_shipments_ui():
        win = Toplevel()
        for r in get_shipments():
            Label(win, text=str(r)).pack()

    def delivery_ui():
        win = Toplevel()
        fields = ["ShipmentID", "Driver", "Route", "Date", "Status"]
        entries = []

        for i, f in enumerate(fields):
            Label(win, text=f).grid(row=i)
            e = Entry(win)
            e.grid(row=1, column=i)
            entries.append(e)


        def save():
            update_delivery([e.get() for e in entries])
            messagebox.showinfo("Saved", "Delivery Updated")

        Button(win, text="Save", command=save).grid(row=5, column=1)

    def incident_ui():
        win = Toplevel()
        fields = ["ShipmentID", "Type", "Description"]
        entries = []

        for i, f in enumerate(fields):
            Label(win, text=f).grid(row=i)
            e = Entry(win)
            e.grid(row=1, column=i)
            entries.append(e)


        def save():
            add_incident([e.get() for e in entries])
            messagebox.showinfo("Saved", "Incident Added")

        Button(win, text="Save", command=save).grid(row=3, column=1)

    def finance_ui():
        win = Toplevel()
        fields = ["ShipmentID", "Cost", "Surcharge", "Status"]
        entries = []

        for i, f in enumerate(fields):
            Label(win, text=f).grid(row=i)
            e = Entry(win)
            e.grid(row=1, column=i)
            entries.append(e)


        def save():
            data = [entries[0].get(), float(entries[1].get()), float(entries[2].get()), entries[3].get()]
            add_finance(data)
            messagebox.showinfo("Saved", "Finance Added")

        Button(win, text="Save", command=save).grid(row=4, column=1)

    def inventory_ui():
        win = Toplevel()

        Label(win, text="Item").grid(row=0)
        item = Entry(win); item.grid(row=0, column=1)

        Label(win, text="Qty").grid(row=1)
        qty = Entry(win); qty.grid(row=1, column=1)

        Label(win, text="Warehouse").grid(row=2)
        wh = Entry(win); wh.grid(row=2, column=1)

        def save():
            add_inventory((item.get(), qty.get(), wh.get()))
            messagebox.showinfo("Saved", "Inventory Added")

        Button(win, text="Save", command=save).grid(row=3, column=1)

    def warehouse_ui():
        win = Toplevel()

        Label(win, text="Item").grid(row=0)
        item = Entry(win); item.grid(row=0, column=1)

        Label(win, text="Qty").grid(row=1)
        qty = Entry(win); qty.grid(row=1, column=1)

        Label(win, text="Type").grid(row=2)
        typ = Entry(win); typ.grid(row=2, column=1)

        Label(win, text="Warehouse").grid(row=3)
        wh = Entry(win); wh.grid(row=3, column=1)

        def save():
            add_activity((item.get(), qty.get(), typ.get(), wh.get()))
            messagebox.showinfo("Saved", "Activity Added")

        Button(win, text="Save", command=save).grid(row=4, column=1)

    def report_ui():
        win = Toplevel()
        for r in shipment_summary():
            Label(win, text=str(r)).pack()

    root = Tk()
    root.title("Login")

    welcome = tkinter.Label(root, text="Welcome to Logistics Central System", font=("Arial", 20, "bold")).pack(pady=(0, 100), padx=100)
    
    Label(root, text="Username", font=("Arial", 18)).pack()
    user_entry = Entry(root)
    user_entry.pack()

    Label(root, text="Password", font=("Arial", 18)).pack()
    pass_entry = Entry(root, show="*")
    pass_entry.pack()

    Button(root, text="Login", font=("Arial", 18), command=do_login).pack()

    root.mainloop()