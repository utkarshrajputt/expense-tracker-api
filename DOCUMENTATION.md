# Personal Expense Tracker - Technical Documentation

## Overview

A Personal Expense Tracker API for managing expenses in Rupees (₹). This is a RESTful API with a web interface for easy testing and usage.

## Architecture & Design Decisions

### Technology Stack

- **Backend**: Flask (Python web framework)
- **Database**: SQLite with SQLAlchemy ORM
- **Frontend**: Vanilla HTML/CSS/JavaScript
- **Currency**: Rupees (₹)

### Design Principles

- **RESTful API**: Standard HTTP methods (GET, POST, PUT, DELETE)
- **Input Validation**: Comprehensive validation with meaningful error messages
- **Error Handling**: Proper HTTP status codes (200, 201, 400, 404, 500)
- **CORS Enabled**: Frontend can communicate with API
- **Responsive Design**: Works on desktop and mobile devices

### Database Schema

**Expense Table:**

```sql
CREATE TABLE expense (
    id INTEGER PRIMARY KEY,
    amount FLOAT NOT NULL,
    date DATE NOT NULL,
    note VARCHAR(200) NOT NULL,
    category VARCHAR(50) DEFAULT 'general',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

## API Specification

### Base URL

`http://localhost:5000/api`

### Endpoints

#### 1. GET /expenses

**Purpose**: Retrieve all expenses with optional filtering

**Query Parameters:**

- `category` (optional): Filter by expense category
- `start_date` (optional): Filter from date (YYYY-MM-DD format)
- `end_date` (optional): Filter to date (YYYY-MM-DD format)

**Response:**

```json
{
  "expenses": [
    {
      "id": 1,
      "amount": 250.0,
      "date": "2025-10-04",
      "note": "Grocery shopping",
      "category": "groceries",
      "created_at": "2025-10-04T10:30:00"
    }
  ],
  "total": 1
}
```

#### 2. POST /expenses

**Purpose**: Add a new expense

**Request Body:**

```json
{
  "amount": 250.0,
  "date": "2025-10-04",
  "note": "Grocery shopping",
  "category": "groceries"
}
```

**Response (201 Created):**

```json
{
  "message": "Expense added successfully",
  "expense": {
    "id": 1,
    "amount": 250.0,
    "date": "2025-10-04",
    "note": "Grocery shopping",
    "category": "groceries",
    "created_at": "2025-10-04T10:30:00"
  }
}
```

#### 3. PUT /expenses/{id}

**Purpose**: Update an existing expense

**Request Body (all fields optional):**

```json
{
  "amount": 300.0,
  "note": "Updated grocery shopping",
  "category": "food"
}
```

#### 4. DELETE /expenses/{id}

**Purpose**: Delete an expense

**Response:**

```json
{
  "message": "Expense deleted successfully"
}
```

#### 5. GET /expenses/summary

**Purpose**: Get expense analytics and summary

**Query Parameters:**

- `start_date` (optional): Filter from date
- `end_date` (optional): Filter to date

**Response:**

```json
{
  "total_amount": 1500.0,
  "total_count": 6,
  "average_amount": 250.0,
  "category_summary": {
    "groceries": { "total": 500.0, "count": 2 },
    "petrol": { "total": 800.0, "count": 2 },
    "mobile_recharge": { "total": 200.0, "count": 2 }
  },
  "month_summary": {
    "2025-10": { "total": 1500.0, "count": 6 }
  }
}
```

## Indian Context Features

### Currency

- All amounts displayed in Indian Rupees (₹)
- Supports decimal values for paisa

### Categories

Indian-specific expense categories:

- **Groceries** - Daily grocery shopping
- **Petrol** - Fuel expenses
- **Mobile Recharge** - Phone/data recharges
- **Bills** - Electricity, water, gas bills
- **Food** - Restaurant/dining expenses
- **Travel** - Transportation costs
- **Health** - Medical expenses
- **Entertainment** - Movies, events
- **Shopping** - Clothing, electronics
- **General** - Miscellaneous expenses

## Sample Data Examples

### Typical Indian Expenses

```json
[
  {
    "amount": 1200.0,
    "date": "2025-10-04",
    "note": "Monthly grocery shopping at Big Bazaar",
    "category": "groceries"
  },
  {
    "amount": 2000.0,
    "date": "2025-10-03",
    "note": "Petrol for car",
    "category": "petrol"
  },
  {
    "amount": 399.0,
    "date": "2025-10-02",
    "note": "Jio mobile recharge",
    "category": "mobile_recharge"
  },
  {
    "amount": 3500.0,
    "date": "2025-10-01",
    "note": "Electricity bill",
    "category": "bills"
  }
]
```

## Input Validation Rules

1. **Amount**:

   - Must be a positive number
   - Supports up to 2 decimal places
   - Example: 250.50

2. **Date**:

   - Must be in YYYY-MM-DD format
   - Example: 2025-10-04

3. **Note**:

   - Required field
   - Maximum 200 characters
   - Cannot be empty

4. **Category**:
   - Optional field
   - Defaults to 'general' if not provided
   - String value

## Error Handling

### HTTP Status Codes

- **200 OK**: Successful GET requests
- **201 Created**: Successful POST requests
- **400 Bad Request**: Validation errors or malformed requests
- **404 Not Found**: Resource not found
- **500 Internal Server Error**: Server-side errors

### Error Response Format

```json
{
  "error": "Error message describing the issue"
}
```

### Validation Error Response

```json
{
  "errors": ["Amount is required", "Date must be in YYYY-MM-DD format"]
}
```

## Web Interface Features

### Dashboard

- Clean, responsive design
- Indian currency display (₹)
- Real-time API interaction

### Add Expense Form

- Amount input with ₹ symbol
- Date picker (defaults to today)
- Note text field
- Category dropdown with Indian categories

### Expense List

- Filterable by category and date range
- Quick edit and delete actions
- Mobile-friendly display

### Summary Analytics

- Total spending overview
- Category-wise breakdown
- Monthly summaries
- Date range filtering

## Assumptions

1. **Single User**: No authentication required (personal use)
2. **Currency**: All amounts in Indian Rupees (₹)
3. **Time Zone**: Indian Standard Time (IST)
4. **Categories**: Predefined categories for Indian context
5. **Storage**: Local SQLite database (no cloud sync)
6. **Network**: Assumes local development environment

## Development Notes

### File Structure

```
expense-tracker/
├── app.py              # Main Flask application
├── index.html          # Web interface
├── test_api.py         # API testing script
├── requirements.txt    # Python dependencies
├── README.md          # Project documentation
├── DOCUMENTATION.md   # This technical documentation
├── expenses.db        # SQLite database (auto-generated)
├── img/               # Screenshots for documentation
│   ├── 1.png
│   ├── 2.png
│   └── 3.png
└── expense_tracker_env/ # Virtual environment
```

### Dependencies

- Flask 2.3.3
- Flask-SQLAlchemy 3.0.5
- Werkzeug 2.3.7

### Testing

The `test_api.py` script provides automated testing of all API endpoints with Indian sample data.

---
