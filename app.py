# Personal Finance Calculator

print("=" * 50)
print("       PERSONAL FINANCE CALCULATOR")
print("=" * 50)

# Personal & Income Details
name = input("Enter Full Name: ")

salary = float(input("Enter Monthly Salary: "))
annual_bonus = float(input("Enter Annual Bonus: "))
side_income = float(input("Enter Monthly Side Income: "))

# Monthly Expense Details
rent = float(input("Enter Monthly Rent: "))
food = float(input("Enter Monthly Food Budget: "))
transport = float(input("Enter Monthly Transport Cost: "))
utilities = float(input("Enter Monthly Utilities: "))
entertainment = float(input("Enter Monthly Entertainment Budget: "))

# Savings Goal Details
current_savings = float(input("Enter Current Savings: "))
target_savings = float(input("Enter Target Savings: "))
goal_months = int(input("Enter Number of Months to Reach Goal: "))


# ---------------- PROCESSING ----------------

# Monthly Bonus
monthly_bonus = annual_bonus / 12

# Total Monthly Income
total_income = salary + monthly_bonus + side_income

# Total Monthly Expenses
total_expenses = rent + food + transport + utilities + entertainment

# Monthly Savings
monthly_savings = total_income - total_expenses

# Annual calculations
annual_income = total_income * 12
annual_expenses = total_expenses * 12
annual_savings = monthly_savings * 12

# Percentages
if total_income > 0:
    rent_percentage = (rent / total_income) * 100
    food_percentage = (food / total_income) * 100
    savings_percentage = (monthly_savings / total_income) * 100
    expense_ratio = (total_expenses / total_income) * 100
else:
    rent_percentage = 0
    food_percentage = 0
    savings_percentage = 0
    expense_ratio = 0

# Savings Goal
savings_gap = max(target_savings - current_savings, 0)

if goal_months > 0:
    required_monthly_savings = savings_gap / goal_months
else:
    required_monthly_savings = 0

if monthly_savings > 0 and savings_gap > 0:
    estimated_months = savings_gap / monthly_savings
elif savings_gap == 0:
    estimated_months = 0
else:
    estimated_months = float("inf")

# Weekly calculations
weekly_income = total_income * 12 / 52
weekly_expenses = total_expenses * 12 / 52

# Daily calculations
daily_income = annual_income / 365
daily_expenses = annual_expenses / 365


# ---------------- OUTPUT ----------------

print("\n" + "=" * 50)
print("             FINANCIAL SUMMARY")
print("=" * 50)

print(f"\nName: {name}")

# Income Breakdown
print("\n--- INCOME BREAKDOWN ---")
print(f"Salary          : ₹{salary:,.2f}")
print(f"Monthly Bonus   : ₹{monthly_bonus:,.2f}")
print(f"Side Income     : ₹{side_income:,.2f}")
print(f"Total Income    : ₹{total_income:,.2f}")

# Expense Breakdown
print("\n--- EXPENSE BREAKDOWN ---")
print(f"Rent            : ₹{rent:,.2f}")
print(f"Food            : ₹{food:,.2f}")
print(f"Transport       : ₹{transport:,.2f}")
print(f"Utilities       : ₹{utilities:,.2f}")
print(f"Entertainment   : ₹{entertainment:,.2f}")
print(f"Total Expenses  : ₹{total_expenses:,.2f}")

# Savings & Analysis
print("\n--- SAVINGS & ANALYSIS ---")
print(f"Monthly Savings         : ₹{monthly_savings:,.2f}")
print(f"Savings Rate            : {savings_percentage:.2f}%")
print(f"Expense Ratio           : {expense_ratio:.2f}%")
print(f"Annual Savings Potential: ₹{annual_savings:,.2f}")

# Savings Goal Planning
print("\n--- SAVINGS GOAL PLANNING ---")
print(f"Current Savings         : ₹{current_savings:,.2f}")
print(f"Target Savings          : ₹{target_savings:,.2f}")
print(f"Savings Gap             : ₹{savings_gap:,.2f}")
print(f"Desired Time            : {goal_months} months")
print(f"Needed Monthly Saving   : ₹{required_monthly_savings:,.2f}")

if estimated_months == float("inf"):
    print("Estimated Time to Goal : Not possible with current savings")
else:
    print(f"Estimated Time to Goal : {estimated_months:.2f} months")

# Weekly & Daily View
print("\n--- WEEKLY & DAILY VIEW ---")
print(f"Weekly Income    : ₹{weekly_income:,.2f}")
print(f"Weekly Expenses  : ₹{weekly_expenses:,.2f}")
print(f"Daily Income     : ₹{daily_income:,.2f}")
print(f"Daily Expenses   : ₹{daily_expenses:,.2f}")

# Annual Overview
print("\n--- ANNUAL OVERVIEW ---")
print(f"Annual Income             : ₹{annual_income:,.2f}")
print(f"Annual Expenses           : ₹{annual_expenses:,.2f}")
print(f"Estimated Annual Savings  : ₹{annual_savings:,.2f}")

print("\n" + "=" * 50)
print("        END OF FINANCIAL SUMMARY")
print("=" * 50)