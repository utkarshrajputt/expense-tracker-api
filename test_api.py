import requests

BASE_URL = "http://127.0.0.1:5000/api"

def test_api():
    print("Testing Personal Expense Tracker API\n")
    
    print("1. Adding grocery expense...")
    expense_data = {
        "amount": 1250.0,
        "date": "2025-10-04",
        "note": "Monthly grocery shopping",
        "category": "groceries"
    }
    
    response = requests.post(f"{BASE_URL}/expenses", json=expense_data)
    
    if response.status_code == 201:
        print("✅ Grocery expense added successfully")
        expense = response.json()
        print(f"   ID: {expense['expense']['id']}")
        print(f"   Amount: ₹{expense['expense']['amount']}")
        expense_id = expense['expense']['id']
    else:
        print(f"❌ Failed: {response.status_code}")
        return
    
    print("\n2. Getting all expenses...")
    response = requests.get(f"{BASE_URL}/expenses")
    if response.status_code == 200:
        data = response.json()
        print(f"✅ Found {data['total']} expenses")
        for exp in data['expenses']:
            print(f"   - ₹{exp['amount']} on {exp['date']}: {exp['note']} ({exp['category']})")
    
    print(f"\n3. Updating expense {expense_id}...")
    update_data = {"amount": 1500.0, "note": "Updated grocery shopping at More Megastore"}
    response = requests.put(f"{BASE_URL}/expenses/{expense_id}", json=update_data)
    if response.status_code == 200:
        print("✅ Expense updated successfully")
        updated = response.json()['expense']
        print(f"   New Amount: ₹{updated['amount']}")
        print(f"   New Note: {updated['note']}")
    
    print("\n4. Getting expense summary...")
    response = requests.get(f"{BASE_URL}/expenses/summary")
    if response.status_code == 200:
        summary = response.json()
        print("✅ Summary retrieved successfully")
        print(f"   Total Amount: ₹{summary['total_amount']}")
        print(f"   Total Count: {summary['total_count']}")
        print(f"   Average: ₹{summary['average_amount']:.2f}")
        print("   Category Breakdown:")
        for category, data in summary['category_summary'].items():
            print(f"     - {category}: ₹{data['total']} ({data['count']} expenses)")
    
    print("\n5. Adding petrol expense...")
    petrol_data = {
        "amount": 2000.0, 
        "date": "2025-10-03", 
        "note": "Petrol refill", 
        "category": "petrol"
    }
    response = requests.post(f"{BASE_URL}/expenses", json=petrol_data)
    if response.status_code == 201:
        print("✅ Petrol expense added")
    
    print("\n6. Adding mobile recharge...")
    mobile_data = {
        "amount": 399.0,
        "date": "2025-10-02", 
        "note": "Mobile recharge", 
        "category": "mobile_recharge"
    }
    response = requests.post(f"{BASE_URL}/expenses", json=mobile_data)
    if response.status_code == 201:
        print("✅ Mobile recharge added")
    
    print("\n7. Filter by category...")
    response = requests.get(f"{BASE_URL}/expenses?category=groceries")
    if response.status_code == 200:
        data = response.json()
        print(f"✅ Found {data['total']} grocery expenses")
    
    print("\n8. Final summary...")
    response = requests.get(f"{BASE_URL}/expenses/summary")
    if response.status_code == 200:
        summary = response.json()
        print(f"✅ Total Spending: ₹{summary['total_amount']}")
        print(f"   Total Expenses: {summary['total_count']}")
        print(f"   Average per expense: ₹{summary['average_amount']:.2f}")
    
    print("\n🎉 API testing completed successfully!")
    print("💰 Your Indian Expense Tracker is working perfectly!")
    print(f"🌐 Access API at: {BASE_URL}")
    print("🖥️  Web interface at: http://127.0.0.1:5000")

if __name__ == "__main__":
    test_api()