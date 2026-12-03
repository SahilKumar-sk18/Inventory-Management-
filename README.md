📦 Inventory Management System

A simple, menu-driven Inventory Management System built using Python. This project allows users to manage product records, track stock quantities, update product information, and calculate the total value of available inventory.

It is a beginner-friendly Python project designed to practice programming fundamentals, data structures, conditional statements, loops, exception handling, and CRUD operations.

🚀 Features

1. Add Product:
Add new products to the inventory.
Store Product ID, Product Name, Category, Price, and Quantity.
Prevent duplicate Product IDs.
Prevent negative prices and quantities.

2. View Products
Display all available products.
Show complete product information.
Display a message if the inventory is empty.

3. Search Product
Search for a product using its unique Product ID.
Display product details when a match is found.
Show an appropriate message if the product does not exist.

4. Update Product
Update existing product information.
Supports updating:
Product Name
Product Category
Product Price
Product Quantity
Validates numeric inputs before updating records.

5. Delete Product
Delete a product using its Product ID.
Display a confirmation message after successful deletion.
Handle cases where the product does not exist.

6. Calculate Total Inventory Value
Calculate the total monetary value of all products in inventory.
Formula:
Total Inventory Value = Σ (Product Price × Product Quantity)

7. Exit
Safely exit the application.
🛠️ Technologies Used
Programming Language: Python
Data Structure: List and Dictionary
Concepts: Loops, Conditional Statements, Functions of Built-in Python, Exception Handling, CRUD Operations

IDE: Visual Studio Code

📂 Project Structure

Inventory-Management-System/
│
├── inventory.py
│
└── README.md

⚙️ Installation and Execution

Step 1: Install Python

Download and install Python from:

https://www.python.org/downloads/

Step 2: Clone the Repository

git clone https://github.com/SahilKumar-sk18/Inventory-Management-System.git

Step 3: Open the Project Folder

cd Inventory-Management-System

Step 4: Run the Application

python inventory.py

💻 Application Menu

========== INVENTORY MANAGEMENT SYSTEM ==========

1. Add Product
2. View Products
3. Search Product
4. Update Product
5. Delete Product
6. Calculate Total Inventory Value
7. Exit

Enter your choice:

🧠 Concepts Practiced

This project helped practice the following Python concepts:
Lists and Dictionaries
While Loops and For Loops
If-Else Conditional Statements
User Input Handling
Type Conversion
Try-Except Exception Handling
List Traversal and Searching
CRUD Operations
Basic Data Validation
Inventory Value Calculation


🔮 Future Improvements
The following features can be added to make the project more advanced:
MySQL database integration.
Permanent storage of product records.
Graphical User Interface using Tkinter.
Low-stock alerts.
Product sorting and filtering.
Sales and purchase management.

Inventory reports.
User authentication and login system.
