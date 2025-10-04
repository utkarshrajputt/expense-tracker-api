# Personal Expense Tracker API

A Personal Expense Tracker with REST API and clean web interface for easy expense management.

## 🌟 Features

### Core Functionality

- ✅ **Add Expense** - Record expenses with amount (₹), date, and notes
- ✅ **View Expenses** - List all expenses with filtering options
- ✅ **Update Expense** - Modify existing expense details
- ✅ **Delete Expense** - Remove unwanted expenses
- ✅ **Data Persistence** - SQLite database storage
- ✅ **Input Validation** - Comprehensive error handling

### Advanced Features

- 🏷️ **Categories** - Groceries, Petrol, Mobile Recharge, Bills, etc.
- 📊 **Summary Reports** - Total spending, category-wise breakdown, monthly summaries
- 🔍 **Smart Filtering** - Filter by date range and category
- 💻 **Web Interface** - Clean, responsive UI for easy testing
- 🌐 **REST API** - Professional API design with proper HTTP methods

## 🚀 Quick Start

### Prerequisites

- Python 3.7+
- pip (Python package manager)

### Installation & Setup

1. **Clone/Download the project**

   ```bash
   cd expense-tracker
   ```

2. **Create virtual environment (recommended)**

   ```bash
   python -m venv expense_tracker_env
   expense_tracker_env\Scripts\activate  # Windows
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**

   ```bash
   python app.py
   ```

5. **Access the application**
   - **Web Interface**: Open `http://localhost:5000` in your browser
   - **API Base URL**: `http://localhost:5000/api`

## 📱 Screenshots

### Web Interface

![Main Interface](img/1.png)
_Clean and intuitive expense management interface_

![Add Expense Form](img/2.png)
_Easy expense entry with expense categories_

![Analytics Dashboard](img/3.png)
_Comprehensive expense analytics and summaries_

## API Endpoints

### Get Expenses

`GET /api/expenses`

Query parameters:

- `category` - Filter by category
- `start_date` - Filter from date (YYYY-MM-DD)
- `end_date` - Filter to date (YYYY-MM-DD)

### Add Expense

`POST /api/expenses`

Request body:

```json
{
  "amount": 25.5,
  "date": "2025-10-04",
  "note": "Lunch at cafe",
  "category": "food"
}
```

### Update Expense

`PUT /api/expenses/{id}`

### Delete Expense

`DELETE /api/expenses/{id}`

### Get Summary

`GET /api/expenses/summary`

Returns total amounts, counts, and breakdowns by category and month.

## Testing

Run the test script:

```bash
python test_api.py
```

## Technical Details

- **Database**: SQLite with SQLAlchemy ORM
- **Validation**: Input validation with error responses
- **Error Handling**: Appropriate HTTP status codes
- **Data Format**: JSON requests and responses

## 🧪 Testing

### Automated Testing

Run the comprehensive API test script:

```bash
python test_api.py
```

### Manual Testing

Use the web interface at `http://localhost:5000` or test API endpoints directly:

```bash
# Add a sample expense
curl -X POST http://localhost:5000/api/expenses \
  -H "Content-Type: application/json" \
  -d '{"amount": 250.50, "date": "2025-10-04", "note": "Grocery at Big Bazaar", "category": "groceries"}'

# Get all expenses
curl http://localhost:5000/api/expenses

# Get summary
curl http://localhost:5000/api/expenses/summary
```

## 🏗️ Technical Architecture

- **Backend**: Flask (Python)
- **Database**: SQLite with SQLAlchemy ORM
- **Frontend**: HTML/CSS/JavaScript
- **API Design**: RESTful with JSON responses
- **Currency**: Indian Rupees (₹)

## 📋 Project Structure

```
expense-tracker/
├── app.py              # Main Flask application with API endpoints
├── index.html          # Web interface for testing
├── test_api.py         # Automated API testing script
├── requirements.txt    # Python dependencies
├── README.md          # Project documentation (this file)
├── DOCUMENTATION.md   # Detailed technical documentation
├── expenses.db        # SQLite database (auto-created)
├── img/               # Screenshots for documentation
│   ├── 1.png          # Main interface screenshot
│   ├── 2.png          # Add expense form screenshot
│   └── 3.png          # Analytics dashboard screenshot
└── expense_tracker_env/ # Virtual environment (if created)
```

## 📄 Documentation Files

1. **README.md** - Main project documentation with setup instructions
2. **DOCUMENTATION.md** - Comprehensive technical documentation with API specs
3. **Screenshots** - Visual documentation in `img/` folder

## 🇮🇳 Indian Context Features

### Currency

- All amounts in Indian Rupees (₹)
- Supports paisa with decimal values

### Categories

Indian-specific expense categories:

- **Groceries** - Daily shopping at stores like Big Bazaar, Reliance Fresh
- **Petrol** - Fuel expenses for vehicles
- **Mobile Recharge** - Jio, Airtel, Vi recharges
- **Bills** - Electricity, water, gas bills
- **Food** - Restaurant and food delivery expenses
- **Travel** - Auto, bus, train, flight expenses
- **Health** - Medical and pharmacy expenses

### Sample Indian Expenses

```json
{
  "amount": 1200.0,
  "date": "2025-10-04",
  "note": "Monthly grocery at Big Bazaar",
  "category": "groceries"
}
```

## 🎯 Project Deliverables

✅ **Source Code**: Complete Flask API with web interface  
✅ **README.md**: Setup instructions and features  
✅ **Documentation**: Comprehensive technical documentation  
✅ **Screenshots**: Visual documentation of the application  
✅ **Sample Data**: Comprehensive examples and test cases

---
