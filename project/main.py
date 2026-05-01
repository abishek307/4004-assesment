from data_loader import create_tables
from auth import create_user
from gui import start_gui

def main():
    create_tables()
    create_user("admin", "admin123")
    start_gui()

if __name__ == "__main__":
    main()