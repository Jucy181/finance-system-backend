# Finance System Backend

## Overview
This project is a Python-based finance tracking backend system built using Django and Django REST Framework. It allows users to manage financial transactions and view summaries of their income and expenses.

---

## Features

- Create, Read, Update, Delete (CRUD) transactions
- Filter transactions by type and category
- Summary API for:
  - Total income
  - Total expenses
  - Balance calculation
- Basic user model with roles (viewer, analyst, admin)
- Admin panel for managing users and transactions

---

## Tech Stack

- Python
- Django
- Django REST Framework
- SQLite (default database)

---

## API Endpoints

### Transactions

- `GET /api/transactions/` → List all transactions
- `POST /api/transactions/` → Create transaction
- `PUT /api/transactions/{id}/` → Update transaction
- `DELETE /api/transactions/{id}/` → Delete transaction

### Filtering

- `/api/transactions/?type=income`
- `/api/transactions/?category=food`

---

### Summary

- `GET /api/summary/?user_id=1`

Example Response:

```json
{
  "total_income": 5000,
  "total_expense": 2000,
  "balance": 3000
}

## How to Run

1. Install dependencies:
   pip install django djangorestframework

2. Run migrations:
   python manage.py makemigrations
   python manage.py migrate

3. Start server:
   python manage.py runserver

4. Access API:
   http://127.0.0.1:8000/api/
   
5. Create superuser (optional):
   python manage.py createsuperuser

## Architecture
User → API (Views) → Services → Models → Database