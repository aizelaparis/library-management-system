# Django Library Management System

A modern library management system built with Django 4.2 and MySQL.

## Features

- 📚 Book catalog with search and browse
- 👤 User registration and authentication
- 📖 Borrow and return books
- 📊 Track borrowing history
- ⏰ 14-day loan period
- 🎨 Modern, responsive UI design

## Technology Stack

- **Backend**: Django 4.2
- **Database**: MySQL (via XAMPP)
- **Frontend**: HTML, CSS, JavaScript, Font Awesome
- **Python Version**: 3.13.7

## Installation

### Prerequisites

- Python 3.13.7
- XAMPP (MySQL)
- Git

### Setup Instructions

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/library-management-system.git
cd library-management-system
```

2. Create virtual environment:
```bash
python -m venv library_env
library_env\Scripts\activate
```

3. Install dependencies:
```bash
pip install django==4.2
pip install mysqlclient
```

4. Create MySQL database:
- Start XAMPP MySQL
- Create database named `library_db`

5. Run migrations:
```bash
python manage.py migrate
```

6. Create superuser:
```bash
python manage.py createsuperuser
```

7. Run the server:
```bash
python manage.py runserver
```

8. Visit: `http://127.0.0.1:8000/`

## Project Structure
```
library_project/
├── library_system/       # Project settings
├── books/                # Main app
│   ├── models.py        # Book and BorrowRecord models
│   ├── views.py         # View functions
│   ├── urls.py          # URL routing
│   ├── admin.py         # Admin configuration
│   └── templates/       # HTML templates
├── manage.py
└── README.md
```

## Usage

### Admin Panel
- URL: `http://127.0.0.1:8000/admin/`
- Add books, manage users, view borrow records

### User Features
- Browse available books
- Register and login
- Borrow books (14-day period)
- Return books
- View borrowing history

## Database Schema

### Book Model
- title, author, isbn
- published_date
- total_copies, available_copies
- description

### BorrowRecord Model
- book (ForeignKey)
- borrower (ForeignKey to User)
- borrow_date, due_date, return_date
- status (borrowed/returned)


## License

Educational Project