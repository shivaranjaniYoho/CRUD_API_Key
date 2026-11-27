# Customer CRUD API with API Key Authentication

## Project Description
A REST API built using **FastAPI, PostgreSQL, and SQLAlchemy** to manage customer records.

The API supports creating, reading, updating, and deleting customers with API key authentication.

## Technologies Used
- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic
- Uvicorn
- Python-dotenv

## Features
- Create a new customer
- Retrieve all customers
- Retrieve a customer by ID
- Update customer details
- Delete a customer
- API key authentication using `X-API-Key`
- Email validation
- Duplicate email checking
- Pagination
- Search customers by name
- Email database index
- Proper HTTP error handling

## Installation

### 1. Clone the repository
```bash
git clone https://github.com/shivaranjaniYoho/CRUD_API_Key.git
cd CRUD_API_Key
```

### 2. Create a virtual environment
```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell:
```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies
```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project folder:

```env
DATABASE_URL=postgresql+psycopg2://postgres:YOUR_PASSWORD@localhost:5432/crud_api_db
API_KEY=your_secret_api_key
```

Replace `YOUR_PASSWORD` with your PostgreSQL password.

**Important:** Never upload your `.env` file to GitHub.

### 6. Run the application
```bash
uvicorn main:app --reload
```

## API Documentation

Open the Swagger documentation:

http://127.0.0.1:8000/docs

Authorize using the `X-API-Key` header before testing protected endpoints.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Home page |
| POST | `/customers` | Create customer |
| GET | `/customers` | Get all customers |
| GET | `/customers/{customer_id}` | Get customer by ID |
| PUT | `/customers/{customer_id}` | Update customer |
| DELETE | `/customers/{customer_id}` | Delete customer |

## Pagination and Search

Retrieve customers using pagination:

```text
GET /customers?page=1&per_page=10
```

Search customers by name:

```text
GET /customers?name=Arun
```

Both can be combined:

```text
GET /customers?page=1&per_page=10&name=Arun
```

## Error Handling

- `400` – Invalid pagination values
- `401` – API key missing
- `403` – Invalid API key
- `404` – Customer not found
- `409` – Duplicate email address
- `422` – Validation error

## Author
**Shivaranjani**

GitHub: https://github.com/shivaranjaniYoho