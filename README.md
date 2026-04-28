# Inventory Management System

A professional **Inventory Management System** built using **Python Flask, SQLite, Bootstrap, and JavaScript**.  
This system helps businesses manage products, suppliers, and stock transactions efficiently with a modern dashboard.

---

# Features

✔ Secure Login System  
✔ Product Management (Add / Edit / Delete)  
✔ Supplier Management  
✔ Stock Transaction Tracking (IN / OUT)  
✔ Analytics Dashboard  
✔ Professional UI using Bootstrap  
✔ Modal Forms for Quick Actions  
✔ SQLite Database Integration  

---

# Tech Stack

Frontend
- HTML5
- CSS3
- Bootstrap 5
- JavaScript

Backend
- Python
- Flask

Database
- SQLite

Tools
- Git
- GitHub

---

# Project Structure
inventory-system
│
├── app.py
├── database.db
│
├── templates
│ ├── login.html
│ ├── dashboard.html
│ ├── products.html
│ ├── suppliers.html
│ ├── transactions.html
│
├── static
│ ├── css
│ │ └── style.css
│ ├── js
│ │ └── script.js
│
├── screenshots
│ ├── dashboard.png
│ ├── products.png
│ ├── suppliers.png
│
├── requirements.txt
└── README.md

---

# Database Tables

## Users
| Field | Type |
|-----|-----|
| id | Integer |
| username | Text |
| password | Text |

## Products
| Field | Type |
|------|------|
| ProductID | Integer |
| ProductName | Text |
| Price | Real |
| Quantity | Integer |

## Suppliers
| Field | Type |
|------|------|
| SupplierID | Integer |
| SupplierName | Text |
| Phone | Text |
| Address | Text |

## Transactions
| Field | Type |
|------|------|
| TransactionID | Integer |
| ProductID | Integer |
| SupplierID | Integer |
| Type | IN / OUT |
| Quantity | Integer |
| Date | Date |

---

# Installation Guide

### 1 Install Python

Download Python from  
https://python.org

Verify installation

---

### 2 Clone Repository
https://github.com/yourusername/inventory-system.git

---

### 3 Install Dependencies
pip install flask


or


pip install -r requirements.txt


---

### 4 Run Application


python app.py
Open browser


http://127.0.0.1:5000


---

# Dashboard Modules

### Authentication
Secure login system to protect the system.

### Product Management
Add, edit, delete, and view product inventory.

### Supplier Management
Manage supplier contact and address details.

### Stock Transactions
Track inventory movement.

Types:
- Stock IN
- Stock OUT

### Analytics Dashboard
View statistics including:
- Total Products
- Total Suppliers
- Total Transactions
- Inventory Status

---

# Screenshots

## Dashboard

![Dashboard](screenshots/dashboard.png)

## Products Page

![Products](screenshots/products.png)

## Suppliers Page

![Suppliers](screenshots/suppliers.png)

---

# Future Improvements

- Barcode Scanner Integration
- Export Reports (Excel / PDF)
- Role Based Authentication
- Multi-user system
- Cloud database support
- REST API Integration

---

# Author

DHEEPAN RAJ R  
 
---

# License

This project is for **educational and demonstration purposes**.
