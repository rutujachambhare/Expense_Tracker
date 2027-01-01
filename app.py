import pandas as pd
import os 
df = pd.read_csv("data.csv")
df["Date"]=pd.to_datetime(df["Date"])
print("\nExpenses Tracker")
print("\nAll Expenses")
print(df.to_string(index=False))
total_expenses=df["Amount"].sum()
print("\nTotal expenses: ",total_expenses)
average_expenses=df["Amount"].mean()
print("\nAverage expenses: ",round(average_expenses,2))
highest=df.loc[df["Amount"].idxmax()]
print("\nHighest expense: ")
print(highest)
lowest=df.loc[df["Amount"].idxmin()]
print("\nLowest Expenses: ")
print(lowest)
category_expenses=df.groupby("Category")["Amount"].sum()
print("\nCategory wise expenses")
print(category_expenses.sort_values(ascending=False))
df["Month"]=df["Date"].dt.to_period("M").astype(str)
monthly_expenses=df.groupby("Month")["Amount"].sum()
print("\nMonthly expenses")
print(monthly_expenses)
payment_analysis=df.groupby("Payment_method")["Amount"].sum()
print("\nPayment Analysis")
print(payment_analysis)
high_expenses=df[df["Amount"]>500]
print("\nHigh expenses above 500")
print(high_expenses.to_string(index=False))
sorted_expenses = df.sort_values(by="Amount",ascending=False)
print("\nExpenses Sorted from Highest to Lowest:")
print(sorted_expenses.to_string(index=False))
monthly_budget = 12000
print("\nMonthly Budget: ₹", monthly_budget)
for month, amount in monthly_expenses.items():
    remaining = monthly_budget - amount
    print("\nMonth:", month)
    print("Total Spent: ₹", amount)
    if remaining >= 0:
        print("Remaining Budget: ₹", remaining)
    else:
        print("Budget Exceeded By: ₹", abs(remaining))
print("\nMissing Values:")
print(df.isnull().sum())
os.makedirs("expense_report", exist_ok=True)
df.to_csv("expense_report.csv", index=False)
category_expenses.to_csv(
    "output/category_report.csv",
    header=["Total_Amount"]
)
monthly_expenses.to_csv(
    "output/monthly_report.csv",
    header=["Total_Amount"]
)
print("\n================================")
print("Expense Analysis Completed!")
print("Reports saved inside output folder.")
print("================================")
