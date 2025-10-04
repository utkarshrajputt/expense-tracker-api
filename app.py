from flask import Flask, request, jsonify, send_from_directory
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

app = Flask(__name__)

@app.after_request
def after_request(response):
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization')
    response.headers.add('Access-Control-Allow-Methods', 'GET,PUT,POST,DELETE,OPTIONS')
    return response

basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'expenses.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Expense(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    amount = db.Column(db.Float, nullable=False)
    date = db.Column(db.Date, nullable=False)
    note = db.Column(db.String(200), nullable=False)
    category = db.Column(db.String(50), default='general')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'amount': self.amount,
            'date': self.date.isoformat(),
            'note': self.note,
            'category': self.category,
            'created_at': self.created_at.isoformat()
        }

def validate_expense_data(data, required_fields=None):
    if required_fields is None:
        required_fields = ['amount', 'date', 'note']
    
    errors = []
    
    for field in required_fields:
        if field not in data or not data[field]:
            errors.append(f'{field} is required')
    
    if 'amount' in data:
        try:
            amount = float(data['amount'])
            if amount <= 0:
                errors.append('Amount must be greater than 0')
        except (ValueError, TypeError):
            errors.append('Amount must be a valid number')
    
    if 'date' in data:
        try:
            datetime.strptime(data['date'], '%Y-%m-%d')
        except ValueError:
            errors.append('Date must be in YYYY-MM-DD format')
    
    return errors

@app.route('/api/expenses', methods=['GET'])
def get_expenses():
    category = request.args.get('category')
    start_date = request.args.get('start_date')
    end_date = request.args.get('end_date')
    
    query = Expense.query
    
    if category:
        query = query.filter(Expense.category == category)
    
    if start_date:
        try:
            start = datetime.strptime(start_date, '%Y-%m-%d').date()
            query = query.filter(Expense.date >= start)
        except ValueError:
            return jsonify({'error': 'Invalid start_date format. Use YYYY-MM-DD'}), 400
    
    if end_date:
        try:
            end = datetime.strptime(end_date, '%Y-%m-%d').date()
            query = query.filter(Expense.date <= end)
        except ValueError:
            return jsonify({'error': 'Invalid end_date format. Use YYYY-MM-DD'}), 400
    
    expenses = query.order_by(Expense.date.desc()).all()
    return jsonify({
        'expenses': [expense.to_dict() for expense in expenses],
        'total': len(expenses)
    })

@app.route('/api/expenses', methods=['POST'])
def add_expense():
    data = request.get_json()
    
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    
    errors = validate_expense_data(data)
    if errors:
        return jsonify({'errors': errors}), 400
    
    expense = Expense(
        amount=float(data['amount']),
        date=datetime.strptime(data['date'], '%Y-%m-%d').date(),
        note=data['note'],
        category=data.get('category', 'general')
    )
    
    try:
        db.session.add(expense)
        db.session.commit()
        return jsonify({
            'message': 'Expense added successfully',
            'expense': expense.to_dict()
        }), 201
    except Exception:
        db.session.rollback()
        return jsonify({'error': 'Failed to add expense'}), 500

@app.route('/api/expenses/<int:expense_id>', methods=['GET'])
def get_expense(expense_id):
    expense = Expense.query.get(expense_id)
    if not expense:
        return jsonify({'error': 'Expense not found'}), 404
    
    return jsonify({'expense': expense.to_dict()})

@app.route('/api/expenses/<int:expense_id>', methods=['PUT'])
def update_expense(expense_id):
    expense = Expense.query.get(expense_id)
    if not expense:
        return jsonify({'error': 'Expense not found'}), 404
    
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    
    provided_fields = [field for field in ['amount', 'date', 'note'] if field in data]
    errors = validate_expense_data(data, provided_fields)
    if errors:
        return jsonify({'errors': errors}), 400
    
    if 'amount' in data:
        expense.amount = float(data['amount'])
    if 'date' in data:
        expense.date = datetime.strptime(data['date'], '%Y-%m-%d').date()
    if 'note' in data:
        expense.note = data['note']
    if 'category' in data:
        expense.category = data['category']
    
    try:
        db.session.commit()
        return jsonify({
            'message': 'Expense updated successfully',
            'expense': expense.to_dict()
        })
    except Exception:
        db.session.rollback()
        return jsonify({'error': 'Failed to update expense'}), 500

@app.route('/api/expenses/<int:expense_id>', methods=['DELETE'])
def delete_expense(expense_id):
    expense = Expense.query.get(expense_id)
    if not expense:
        return jsonify({'error': 'Expense not found'}), 404
    
    try:
        db.session.delete(expense)
        db.session.commit()
        return jsonify({'message': 'Expense deleted successfully'})
    except Exception:
        db.session.rollback()
        return jsonify({'error': 'Failed to delete expense'}), 500

@app.route('/api/expenses/summary', methods=['GET'])
def get_summary():
    start_date = request.args.get('start_date')
    end_date = request.args.get('end_date')
    
    query = Expense.query
    
    if start_date:
        try:
            start = datetime.strptime(start_date, '%Y-%m-%d').date()
            query = query.filter(Expense.date >= start)
        except ValueError:
            return jsonify({'error': 'Invalid start_date format. Use YYYY-MM-DD'}), 400
    
    if end_date:
        try:
            end = datetime.strptime(end_date, '%Y-%m-%d').date()
            query = query.filter(Expense.date <= end)
        except ValueError:
            return jsonify({'error': 'Invalid end_date format. Use YYYY-MM-DD'}), 400
    
    expenses = query.all()
    
    total_amount = sum(expense.amount for expense in expenses)
    total_count = len(expenses)
    
    category_summary = {}
    for expense in expenses:
        category = expense.category
        if category not in category_summary:
            category_summary[category] = {'total': 0, 'count': 0}
        category_summary[category]['total'] += expense.amount
        category_summary[category]['count'] += 1
    
    month_summary = {}
    for expense in expenses:
        month_key = expense.date.strftime('%Y-%m')
        if month_key not in month_summary:
            month_summary[month_key] = {'total': 0, 'count': 0}
        month_summary[month_key]['total'] += expense.amount
        month_summary[month_key]['count'] += 1
    
    return jsonify({
        'total_amount': total_amount,
        'total_count': total_count,
        'average_amount': total_amount / total_count if total_count > 0 else 0,
        'category_summary': category_summary,
        'month_summary': month_summary
    })

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)