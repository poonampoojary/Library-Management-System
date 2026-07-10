# 📚 Library Management System

A comprehensive web-based **Library Management System** built using **Python, Flask, SQLite, HTML, CSS, JavaScript, and Jinja2**. The system is designed to simplify and automate library operations by providing separate functionalities for administrators and users.

---

## 📖 Overview

This project implements a complete web-based system for managing books, members, borrowing, returns, overdue books, fines, librarians, and reports.

The application provides separate modules for administrators and users:

- **Admin Dashboard:** Provides an overview of total books, members, issued books, recent activities, and overdue books.
- **Book Management:** Allows administrators to add, update, delete, and track books.
- **Member Management:** Manages registered library members and their information.
- **Issue & Return Management:** Handles book borrowing, issue dates, due dates, and returns.
- **Fine Calculation:** Automatically calculates fines for overdue books.
- **Librarian Management:** Allows management of librarian accounts.
- **Reports:** Generates structured reports for books, members, issued books, and overdue books.
- **User Module:** Allows users to browse available books and borrow them for a specified period.

---

## ✨ Key Features

### 📊 Admin Dashboard

The Admin Dashboard provides real-time information about library activities, including:

- Total number of books
- Total registered members
- Number of currently issued books
- Recently issued books
- Overdue books
- Member names and issue dates
- Due dates for borrowed books
- Quick access to all major library management features

---

### 📚 Book Management

Administrators can manage the complete book inventory.

Features include:

- Add new books
- View all available books
- Update existing book information
- Delete books from the system
- Track book availability
- Manage book quantities

Each book can contain information such as:

- Book title
- Author
- Category
- ISBN
- Publisher
- Quantity
- Availability status

---

### 👥 Member Management

The system allows administrators to manage registered library members.

Features include:

- Register new members
- View all registered members
- Update member information
- Remove members
- View borrowing history
- Track books currently borrowed by members

---

### 📤 Issue and Return Management

The system manages the complete lifecycle of book borrowing and returning.

Features include:

- Issue books to registered members
- Record issue dates
- Set due dates
- Process book returns
- Automatically update book availability
- Track currently issued books
- Identify overdue books

The system can enforce a borrowing rule where a member must return their currently issued book before borrowing another book.

---

### 💰 Automatic Fine Calculation

The application automatically identifies overdue books and calculates fines based on the number of delayed days.

Example:

```text
Fine Rate = ₹2 per overdue day
```

The system tracks:

- Issue date
- Due date
- Return date
- Number of overdue days
- Total fine amount

---

### 👨‍💼 Librarian Management

Administrators can manage librarian accounts through the system.

Features include:

- Add new librarians
- View existing librarians
- Manage librarian account information
- Deactivate librarian accounts when necessary

---

### 📊 Reports Generation

The system provides structured reports for important library data.

Available reports include:

- Complete Books Inventory
- Registered Members
- Currently Issued Books
- Overdue Books
- Calculated Overdue Fines

These reports help administrators monitor and manage library operations efficiently.

---

### 👤 User Module

The system provides functionality for library users.

Users can:

- Register and log in
- Browse available books
- View book details
- Check book availability
- Borrow available books
- Select a borrowing period
- View borrowed books
- Check issue and due dates

---

## 🏗️ System Architecture

The Library Management System follows a web-based client-server architecture:

```text
┌───────────────────────┐
│      Web Browser      │
│  HTML / CSS / JS UI   │
└───────────┬───────────┘
            │
            ▼
┌───────────────────────┐
│   Flask Application   │
│       Python          │
│                       │
│  Routes & Business    │
│       Logic           │
└───────────┬───────────┘
            │
            ▼
┌───────────────────────┐
│    SQLite Database    │
│      library.db       │
└───────────────────────┘
```

The browser sends requests to the Flask application. Flask processes the request, performs the required business logic, communicates with the SQLite database, and returns dynamically generated web pages using Jinja2 templates.

---

## 🛠️ Tech Stack

- **Backend:** Python with Flask
- **Database:** SQLite
- **Frontend:** HTML, CSS, JavaScript
- **Template Engine:** Jinja2
- **Web Framework:** Flask
- **Database File:** `library.db`

---

## 📁 Project Structure

```text
Library-Management-System/
│
├── library.py
│   └── Main Flask application and application routes
│
├── setup_db.py
│   └── Database initialization script
│
├── library.db
│   └── SQLite database
│
├── requirements.txt
│   └── Required Python dependencies
│
├── run_library.bat
│   └── Windows script to start the application
│
├── static/
│   ├── CSS files
│   ├── JavaScript files
│   └── Other static resources
│
├── templates/
│   ├── Admin templates
│   ├── User templates
│   ├── Book management pages
│   ├── Member management pages
│   ├── Issue and return pages
│   └── Report pages
│
└── README.md
    └── Project documentation
```

---

## 📋 Prerequisites

Before running the project, ensure that the following are installed:

- Python 3.x
- pip (Python package manager)
- Flask
- A modern web browser

You can check your Python version using:

```bash
python --version
```

You can check pip using:

```bash
pip --version
```

---

## 🚀 Installation

### 1. Clone the Repository

Clone the GitHub repository:

```bash
git clone <your-repository-url>
```

Navigate to the project folder:

```bash
cd Library-Management-System
```

---

### 2. Install Dependencies

Install the required Python packages using:

```bash
pip install -r requirements.txt
```

---

### 3. Initialize the Database

Run the database setup script:

```bash
python setup_db.py
```

This creates the required database tables for:

- Books
- Members
- Issues and returns
- Librarians
- Other required application data

---

## ▶️ Running the Application

Start the Flask application using:

```bash
python library.py
```

Alternatively, Windows users can run:

```bash
run_library.bat
```

Once the application starts, open a web browser and go to:

```text
http://127.0.0.1:5000/
```

---

## 🌐 Application Modules

### Admin Module

The admin can access and manage:

```text
Dashboard
Books
Members
Issue / Return
Librarians
Reports
Overdue Books
```

### User Module

Users can:

```text
Register / Login
Browse Books
Check Availability
Borrow Books
View Due Dates
Track Borrowed Books
```

---

## 🗄️ Database

The application uses **SQLite** as its database.

Database file:

```text
library.db
```

The database stores information related to:

- Books
- Members
- Librarians
- Issued books
- Returned books
- Due dates
- Overdue records
- Fine information

---

## 🔄 Application Workflow

```text
User / Admin
      │
      ▼
Login / Registration
      │
      ▼
Flask Application
      │
      ├──────────────► Admin Dashboard
      │
      ├──────────────► Book Management
      │
      ├──────────────► Member Management
      │
      ├──────────────► Issue / Return
      │
      ├──────────────► Fine Calculation
      │
      └──────────────► Reports
      │
      ▼
SQLite Database
```

---

## 🎯 Project Purpose

The main purpose of this project is to provide an efficient and user-friendly solution for automating library operations.

The application reduces manual work by simplifying:

- Book inventory management
- Member registration
- Book borrowing
- Book returns
- Due-date tracking
- Overdue detection
- Fine calculation
- Librarian management
- Report generation

---

## 🔮 Future Enhancements

Possible future improvements include:

- Email notifications for upcoming due dates
- Automatic overdue reminders
- Online fine payment integration
- Advanced book search and filtering
- Book recommendations
- QR code-based book issue and return
- Role-based authentication
- Data analytics dashboard for library usage
- Exporting reports to PDF or Excel

---

## 📄 License

This project is developed for educational and academic purposes.
