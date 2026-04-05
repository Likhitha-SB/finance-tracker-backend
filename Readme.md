# Finance Tracking Backend (FastAPI)

## Description

This project is a backend system built using FastAPI to manage financial transactions such as income and expenses. It allows users to create, view, update, and delete records, along with generating useful financial summaries.

## Features

* Add transaction (income/expense)
* View all transactions
* Update transaction
* Delete transaction
* Summary (total income, total expense, balance)
* Filter transactions by type, category, and date
* Category-wise breakdown
* Recent transactions
* Basic role-based access (Admin, Viewer, Analyst)

## Tech Stack

* Python
* FastAPI
* SQLite
* SQLAlchemy

## How to Run

1. Install dependencies:
   pip install fastapi uvicorn sqlalchemy

2. Run server:
   uvicorn main:app --reload

3. Open Swagger UI:
   http://127.0.0.1:8000/docs

## API Endpoints

* POST /add-transaction?role=admin
* GET /transactions?role=viewer
* PUT /transaction/{id}?role=admin
* DELETE /transaction/{id}?role=admin
* GET /summary?role=viewer
* GET /transactions/filter?role=viewer
* GET /summary/category?role=viewer
* GET /summary/recent?role=viewer

## Role-Based Access

* Admin: Can create, update, delete transactions
* Viewer: Can view transactions and summaries
* Analyst: Can view and filter transactions

## Validation & Error Handling

* Input validation handled using Pydantic
* Proper HTTP status codes (422, 404, 403)
* Meaningful error messages for invalid operations

## Database

* SQLite used for simplicity
* SQLAlchemy ORM used for database interaction
* Data stored in finance.db file

## Assumptions

* Transaction type is either "income" or "expense"
* Date is stored as string for simplicity
* Role is passed as query parameter for simplicity

## Status

Fully functional backend system with CRUD, analytics, filtering, and role-based access.
