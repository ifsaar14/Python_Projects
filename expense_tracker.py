# Expense Tracker - Aapka pehla project!
print("=== Personal Expense Tracker ===")

# Variables aur Data Types
total_expenses = 0
expenses = []  # List banayenge expenses store karne ke liye

print("\nAapke paas kitne expenses hain?")
num_expenses = int(input("Enter number: "))

# Loop use karke multiple expenses input lenge
for i in range(num_expenses):
    print(f"\nExpense #{i+1}:")
    amount = float(input("Amount: ₹"))
    category = input("Category (Food/Travel/Shopping/Other): ")
    
    # Dictionary banayenge har expense ke liye
    expense = {
        'amount': amount,
        'category': category,
        'date': 'Today'
    }
    
    expenses.append(expense)  # List mein add karenge
    total_expenses += amount

# Results display karenge
print(f"\n=== Summary ===")
print(f"Total Expenses: ₹{total_expenses:.2f}")

# Categories ke hisab se breakdown
categories = {}
for expense in expenses:
    cat = expense['category']
    if cat in categories:
        categories[cat] += expense['amount']
    else:
        categories[cat] = expense['amount']

print("\nCategory-wise breakdown:")
for cat, amt in categories.items():
    percentage = (amt/total_expenses)*100
    print(f"{cat}: ₹{amt:.2f} ({percentage:.1f}%)")

# Conditional logic - Budget check
budget = float(input("\nAapka monthly budget kya hai? ₹"))
if total_expenses > budget:
    print("⚠️  Budget exceed ho gaya!")
else:
    print("✅ Budget ke andar hai!")