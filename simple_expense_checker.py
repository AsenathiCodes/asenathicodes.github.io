
import json

categories = [
    "Stock and supplies",
    "Electricity and water",
    "Transport",
    "Rent",
    "Marketing",
    "Other"
]

expenses = []

print("SIMPLE EXPENSE CHECKER")
print("----------------------")

# Load saved information if available
try:
    with open("expenses.json", "r") as file:
        saved_data = json.load(file)

    load_choice = input("Saved data found. Load it? (yes/no): ").lower()

    if load_choice == "yes":
        budget = saved_data["budget"]
        expenses = saved_data["expenses"]
        print("Saved information loaded successfully.")
    else:
        budget = float(input("Enter your monthly budget: R"))

except FileNotFoundError:
    budget = float(input("Enter your monthly budget: R"))

# Add expenses
while True:
    print("\nADD AN EXPENSE")

    name = input("Enter expense name: ")
    amount = float(input("Enter expense amount: R"))

    print("\nChoose a category:")
    for i, category in enumerate(categories, start=1):
        print(f"{i}. {category}")

    category_choice = int(input("Enter category number: "))
    category = categories[category_choice - 1]

    expenses.append({
        "name": name,
        "amount": amount,
        "category": category
    })

    another = input("Add another expense? (yes/no): ").lower()

    if another != "yes":
        break

# Edit an expense
print("\nEDIT AN EXPENSE")

for i, expense in enumerate(expenses, start=1):
    print(f"{i}. {expense['name']} - R{expense['amount']:.2f}")

edit_choice = int(input("Enter expense number to edit, or 0 to skip: "))

if 1 <= edit_choice <= len(expenses):
    new_name = input("Enter new expense name: ")
    new_amount = float(input("Enter new amount: R"))

    expenses[edit_choice - 1]["name"] = new_name
    expenses[edit_choice - 1]["amount"] = new_amount

    print("Expense updated successfully.")

# Delete an expense
print("\nDELETE AN EXPENSE")

for i, expense in enumerate(expenses, start=1):
    print(f"{i}. {expense['name']} - R{expense['amount']:.2f}")

delete_choice = int(input("Enter expense number to delete, or 0 to skip: "))

if 1 <= delete_choice <= len(expenses):
    deleted_expense = expenses.pop(delete_choice - 1)
    print(f"{deleted_expense['name']} was deleted successfully.")
elif delete_choice == 0:
    print("No expense deleted.")

# Calculate totals
total_expenses = sum(expense["amount"] for expense in expenses)
remaining_budget = budget - total_expenses

print("\nEXPENSE SUMMARY")
print("----------------")

for expense in expenses:
    print(f"{expense['name']}: R{expense['amount']:.2f}")

print(f"\nTotal expenses: R{total_expenses:.2f}")
print(f"Remaining budget: R{remaining_budget:.2f}")

if remaining_budget < 0:
    print("WARNING: You have exceeded your budget!")
else:
    print("You are within your budget.")

# Category breakdown
print("\nCATEGORY BREAKDOWN")

for category in categories:
    category_total = sum(
        expense["amount"]
        for expense in expenses
        if expense["category"] == category
    )

    if category_total > 0:
        print(f"{category}: R{category_total:.2f}")

# Save information
with open("expenses.json", "w") as file:
    json.dump({
        "budget": budget,
        "expenses": expenses
    }, file, indent=4)

print("\nYour expenses have been saved successfully.")





