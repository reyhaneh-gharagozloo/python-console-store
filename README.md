# 🛒 Console Store Management System

A simple **Python console-based store management system** developed as my first programming project.

This project simulates the main flow of a shopping system, including browsing products, managing a shopping cart, checking inventory, finalizing an order, generating an invoice, and simulating payment.

> 🎓 This project was created for learning and practicing Python fundamentals.

## ✨ Features

* 📦 Display available products
* 🛍️ Add products to the shopping cart
* 🗑️ Remove products from the shopping cart
* ✏️ Increase or decrease product quantities
* 📊 Check product inventory
* 🔒 Prevent adding more products than available inventory
* ✅ Finalize the shopping cart
* 🧾 Calculate and display the purchase invoice
* 📄 Save the invoice to `factor.txt`
* 💳 Simulate payment with card number and CVV2 validation
* 🔢 Random CAPTCHA verification before payment
* 📞 Contact information
* ℹ️ About Us section
* 📖 Built-in usage guide

## 🧠 Concepts Practiced

This project helped me practice several core Python concepts:

* Variables and data types
* Dictionaries and nested dictionaries
* Functions
* Loops
* Conditional statements
* User input and validation
* Exception handling
* File handling
* The `random` module
* Shopping cart and inventory logic
* Basic program flow and state management

## 🛍️ Shopping Flow

The program follows a simple shopping process:

1. View available products
2. Add products to the shopping cart
3. Edit or remove products if needed
4. Finalize the shopping cart
5. View the generated invoice
6. Issue the invoice as a text file
7. Complete the simulated payment
8. Clear the shopping cart after successful payment

## 💳 Payment Simulation

The payment section is **only a simulation for educational purposes**.

The program validates:

* 16-digit card number
* 3 or 4-digit CVV2
* A randomly generated arithmetic CAPTCHA

No real payment is processed.

> ⚠️ Do not enter real banking information while running this project.

## 📁 Project Structure

```text
Console-Store/
│
├── store.py
├── factor.txt
└── README.md
```

> `factor.txt` is generated when an invoice is issued.

## ▶️ How to Run

Make sure Python is installed on your system.

Then open a terminal in the project directory and run:

```bash
python store.py
```

If your system uses `python3`, run:

```bash
python3 store.py
```

## 📋 Main Menu

When the program starts, the following options are available:

```text
1. See products
2. Access to shopping cart
3. Payment and display of purchase factor
4. Calling to us
5. About us
6. Usage guide
7. Exit
```

## 📦 Product Management

Each product contains:

* Product ID
* Name
* Description
* Price
* Inventory

Products with zero inventory are not displayed as available products.

The shopping cart also checks inventory before allowing the quantity of a product to be increased.

## 🧾 Invoice

After finalizing the shopping cart, the program can:

* Display the invoice
* Calculate the total price
* Save the invoice into `factor.txt`
* Continue to the simulated payment process

## 🛠️ Technologies

* **Python**
* Python Standard Library
* `random`
* File I/O

No external packages are required.

## 🚀 Future Improvements

Possible improvements for future versions include:

* Using a database instead of in-memory dictionaries
* Separating the project into multiple modules
* Adding a graphical or web interface
* Adding user accounts and authentication
* Improving input validation
* Adding product categories and search
* Using a more secure payment architecture
* Adding automated tests

## 👩🏻‍💻 Author

**Reyhaneh Gharagozloo**

Computer Science Student

This project is part of my journey in learning Python and building real-world projects.

---

⭐ If you find this project interesting, feel free to explore the code and follow my progress as I continue learning and building with Python.

