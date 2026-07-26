# 🏦 Banking Management System using Django

A web-based **Banking Management System** developed using **Python** and **Django** to manage banking operations through a secure and user-friendly interface. The system enables branch administrators to manage customers, accounts, employees, transactions, loans, insurance, credit cards, ATM information, payments, and other banking services.

---

## 📌 Project Overview

The Banking Management System is designed to simplify day-to-day banking operations by providing centralized management of banking data. It offers secure authentication, branch-specific dashboards, and CRUD (Create, Read, Update, Delete) operations for multiple banking entities.

This project demonstrates the use of Django's MVC architecture, database integration, authentication, session management, and dynamic web interfaces.

---

## ✨ Features

- 🔐 Secure Login Authentication
- 🏢 Branch Dashboard
- 👥 Customer Management
- 💳 Account Management
- 💰 Transaction Management
- 🏦 Loan Management
- 💵 Loan Payment Tracking
- 💳 Credit Card Management
- 🛡️ Insurance Management
- 🏧 ATM Management
- 💸 Payment Records
- 👨‍💼 Employee Management
- 📋 Audit Records
- 📑 Banking Services
- CRUD Operations for Banking Data
- Session-based Branch Access

---

## 🛠️ Technologies Used

- Python
- Django
- HTML5
- CSS3
- JavaScript
- Bootstrap
- SQLite / MySQL (depending on configuration)

---

## 📂 Project Structure

```
banking_system/
│
├── authentication/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── templates/
│
├── dashboard/
│   ├── views.py
│   ├── templates/
│   └── static/
│
├── banking_system/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── manage.py
└── db.sqlite3
```

---

## 📊 Database Modules

The system manages the following banking entities:

- Branch
- Customer
- Account
- Employee
- Loan
- Loan Payment
- Transaction
- Payment
- Credit Card
- Insurance
- ATM
- Audit
- Banking Services
- Depositor
- Account Transactions

---

## ⚙️ Installation

### Clone the Repository

```bash
git clone https://github.com/yourusername/Banking-Management-System.git
```

### Navigate to the Project

```bash
cd Banking-Management-System
```

### Create a Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Apply Migrations

```bash
python manage.py migrate
```

### Run the Server

```bash
python manage.py runserver
```

Open your browser and visit:

```
http://127.0.0.1:8000/
```

---

## 🚀 Functional Modules

- User Authentication
- Branch Login
- Customer Login
- Branch Dashboard
- Customer Records
- Account Management
- Transaction Management
- Loan Processing
- Credit Card Details
- Insurance Records
- ATM Information
- Employee Management
- Audit Logs
- Banking Services

---

## 📸 Screenshots

Add screenshots of:

- Login Page
- Branch Dashboard
- Customer Dashboard
- Account Management
- Transactions
- Loan Management

---

## 🎯 Learning Outcomes

- Django Framework
- ORM (Object Relational Mapping)
- Database Design
- CRUD Operations
- Authentication & Authorization
- Session Management
- Web Development
- Banking Database Management

---

## 🔮 Future Enhancements

- Online Fund Transfer
- UPI Integration
- Email Notifications
- SMS Alerts
- Two-Factor Authentication
- Online Banking Portal
- Mobile Application
- Report Generation
- REST API Integration

---

## 👨‍💻 Author

**Adarsh B M**

GitHub: https://github.com/adarshbm07

---

## 📄 License

This project is developed for educational and learning purposes.

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.
