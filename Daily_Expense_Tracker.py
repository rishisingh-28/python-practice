print("Welcome to the Daily Expense Tracker!")
print()
print("Menu:")
print("1. Add a new expense")
print("2. View all expenses")
print("3. Calculate total and average expense")
print("4. Clear all expenses")
print("5. Exit")

expenses=[]

while True:
    Choice=int(input())
    if Choice==5:
        print("Exiting the Daily Expense Tracker. Goodbye!\n")
        break
    elif Choice==1:
        exp=float(input("Enter the amount of expense:"))
        expenses.append(exp)
        print("Expense added successfully!")
    elif Choice == 2:
        if not expenses:
            print ("No expenses recorded yet.")
        else:
            print("Your expenses:")
        for i, expense in enumerate(expenses, start=1):
            print(f"{i}. {expense}")
    elif Choice==3:
        Sum=0
        if not expenses:
            print("No expenses recorded yet.")
        else:
            Sum=sum(expenses)
            print("Total expense:",Sum)
            average=Sum//(len(expenses))
            print("Average expense:", average)
    elif Choice==4:
        expenses.clear()
        print("All expenses cleared.")
    else:
        print("Invalid choice. Please try again.")

    
    