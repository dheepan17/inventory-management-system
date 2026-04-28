import pyodbc

def get_connection():
    conn = pyodbc.connect(
        "DRIVER={SQL Server};"
        "SERVER=localhost\SQLEXPRESS;"   # change to your server name
        "DATABASE=InventoryDB;"
        "Trusted_Connection=yes;"
    )
    return conn