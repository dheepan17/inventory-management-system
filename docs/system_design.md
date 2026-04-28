# Inventory & Sales Management System

A web application to manage products, suppliers, purchases, and sales for retail stores.

Tech Stack:
- Python Flask
- SQL Server
- HTML / CSS
- Bootstrap

## Modules

1. Authentication
2. Dashboard
3. Product Management
4. Supplier Management
5. Purchase Management
6. Sales Management
7. Inventory Tracking
8. Reports

### 1 Authentication
Admin login system to access the application.

### 2 Dashboard
Overview of system statistics.

- Total Products
- Total Suppliers
- Today's Sales
- Low Stock Items

### 3 Product Management
Add, update, delete and view products.

### 4 Supplier Management
Manage supplier details.

### 5 Purchase Management
Record purchases from suppliers and increase stock.

### 6 Sales Management
Record customer sales and decrease stock.

### 7 Inventory Tracking
Monitor product stock levels.

### 8 Reports
Generate reports such as:
- Monthly sales
- Top selling products
- Low stock alerts

## Database Entities

Users
Suppliers
Products
Purchases
PurchaseItems
Sales
SaleItems

## Entity Relationships

Supplier -> Products
Products -> PurchaseItems
Products -> SaleItems
Purchases -> PurchaseItems
Sales -> SaleItems

## Application Pages

Login Page
Dashboard
Products Page
Suppliers Page
Purchases Page
Sales Page
Reports Page

## Dashboard Layout

Top Statistics Cards:

- Total Products
- Total Suppliers
- Today's Revenue
- Low Stock Items

Below:

- Recent Sales Table