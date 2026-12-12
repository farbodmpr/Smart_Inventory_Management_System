# Smart Inventory Management System

A console-based inventory and sales management application developed using Python.

## Overview

Smart Inventory Management System is a Python project designed to manage products, monitor inventory levels, process sales, and generate basic sales reports.

The application provides a menu-driven interface that allows users to perform inventory and sales operations through the terminal.

## Features

### Inventory Management
- Add new products.
- Display all available products.
- Search products by name or category.
- Remove products from inventory.
- Update product stock.
- Sort products by name, price, or stock quantity.
- Identify low-stock products.

### Sales Management
- Create a shopping cart.
- Add multiple products to a cart.
- Validate available stock before adding products.
- Calculate the total purchase amount.
- Confirm or cancel sales.
- Automatically update inventory after a successful sale.

### Sales Reports
- View total revenue.
- View the number of transactions.
- Track the total number of items sold.
- Calculate average transaction value.
- Review sales history.

## Project Structure

```text
Smart-Inventory-Management-System/
│
├── main.py
│
├── inventory/
│   ├── __init__.py
│   └── store.py
│
├── utilities/
│   ├── __init__.py
│   └── helpers.py
│
├── .gitignore
└── README.md
```

## Python Concepts Used

- Variables and Data Types
- Lists and Dictionaries
- Functions and Modules
- Loops and Conditional Statements
- Match-Case Statements
- Lambda Functions
- Decorators
- Generators
- Type Hints
- List and Dictionary Operations

## Requirements

- Python 3.10 or newer
- No external Python packages required.

## Installation and Usage

1. Clone the repository:

```bash
git clone https://github.com/farbodmpr/smart-inventory-management-system.git
```

2. Navigate to the project directory:

```bash
cd Smart-Inventory-Management-System
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate the virtual environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

5. Run the application:

```bash
python main.py
```

## Data Storage

This project currently uses in-memory data structures to manage products and sales.

Product information and sales history are not permanently stored. Data is reset when the application is closed.

## Project Purpose

This project was developed as a Python programming portfolio project to practice modular programming, data structures, functions, and intermediate Python programming concepts.

## Author

farbodmpr