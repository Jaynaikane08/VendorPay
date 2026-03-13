# VendorPay

VendorPay is a backend financial transaction management service built
using **Python, Django, and Django REST Framework**. It tracks merchant
transactions, records customer payments, processes vendor payouts, and
calculates real-time merchant balances.

## Features

-   Merchant management system
-   Record customer payments
-   Record vendor payouts
-   Real-time balance calculation
-   RESTful API endpoints
-   SQL-based transaction aggregation
-   Admin dashboard for managing data

## Technologies Used

-   Python
-   Django
-   Django REST Framework
-   SQLite / SQL
-   REST API

## Project Structure

vendorpay/ │ ├── manage.py ├── vendorpay/ │ ├── settings.py │ ├──
urls.py │ └── **init**.py │ ├── payments/ │ ├── models.py │ ├── views.py
│ ├── serializers.py │ ├── urls.py │ └── admin.py

## Installation

Clone the repository

git clone https://github.com/Jaynaikane08/vendorpay.git

Navigate to the project folder

cd vendorpay

Install dependencies

pip install django djangorestframework

Run database migrations

python manage.py migrate

Start the server

python manage.py runserver

## API Endpoints

Merchants

GET /api/merchants/\
POST /api/merchants/

Payments

GET /api/payments/\
POST /api/payments/

Payouts

GET /api/payouts/\
POST /api/payouts/

Merchant Balance

GET /api/balance/`<merchant_id>`{=html}/

## Example Use Case

VendorPay can be used in payment platforms or fintech systems to:

-   Track merchant payments
-   Record vendor payouts
-   Maintain transaction history
-   Calculate real-time balances for merchants

## Author

Jayendrasingh Naikane\
GitHub: https://github.com/Jaynaikane08
