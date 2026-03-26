# Digital Farm Assistant with Login and Profit Calculation

class Farm:
    def __init__(self):
        self.crops = []
        self.workers = []
        self.expenses = []
        self.income = []

    # Add Crop
    def add_crop(self):
        name = input("Enter crop name: ")
        planting = input("Enter planting date: ")
        harvest = input("Enter harvest date: ")

        crop = {
            "name": name,
            "planting": planting,
            "harvest": harvest
        }

        self.crops.append(crop)
        print("Crop added successfully!\n")

    # View Crops
    def view_crops(self):
        if len(self.crops) == 0:
            print("No crops available.\n")
        else:
            print("\nCrop List")
            for crop in self.crops:
                print("Crop:", crop["name"])
                print("Planting Date:", crop["planting"])
                print("Harvest Date:", crop["harvest"])
                print("--------------------")

    # Add Worker
    def add_worker(self):
        name = input("Enter worker name: ")
        work = input("Enter work assigned: ")
        salary = float(input("Enter salary: "))

        worker = {
            "name": name,
            "work": work,
            "salary": salary
        }

        self.workers.append(worker)
        print("Worker added successfully!\n")

    # View Workers
    def view_workers(self):
        if len(self.workers) == 0:
            print("No workers available.\n")
        else:
            print("\nWorker List")
            for worker in self.workers:
                print("Name:", worker["name"])
                print("Work:", worker["work"])
                print("Salary:", worker["salary"])
                print("--------------------")

    # Add Expense
    def add_expense(self):
        item = input("Enter expense item: ")
        amount = float(input("Enter expense amount: "))

        expense = {
            "item": item,
            "amount": amount
        }

        self.expenses.append(expense)

        print("Expense recorded successfully!\n")

    # View Expenses
    def view_expenses(self):
        total = 0
        if len(self.expenses) == 0:
            print("No expenses recorded.\n")
        else:
            print("\nExpense List")
            for expense in self.expenses:
                print("Item:", expense["item"])
                print("Amount:", expense["amount"])
                print("--------------------")
                total += expense["amount"]

            print("Total Expenses:", total)

    # Add Income
    def add_income(self):
        crop = input("Enter crop name: ")
        amount = float(input("Enter income amount: "))

        income = {
            "crop": crop,
            "amount": amount
        }

        self.income.append(income)

        print("Income recorded successfully!\n")

    # View Income
    def view_income(self):
        total = 0
        if len(self.income) == 0:
            print("No income recorded.\n")
        else:
            print("\nIncome List")
            for inc in self.income:
                print("Crop:", inc["crop"])
                print("Amount:", inc["amount"])
                print("--------------------")
                total += inc["amount"]

            print("Total Income:", total)

    # Profit Calculation
    def calculate_profit(self):

        total_expense = sum(exp["amount"] for exp in self.expenses)
        total_income = sum(inc["amount"] for inc in self.income)

        profit = total_income - total_expense

        print("\n===== PROFIT REPORT =====")
        print("Total Income:", total_income)
        print("Total Expenses:", total_expense)
        print("Net Profit:", profit)
        print("=========================\n")


# Login System
def login():
    username = "admin"
    password = "1234"

    print("=====Digital Farm Assistant LOGIN =====")

    u = input("Enter Username: ")
    p = input("Enter Password: ")

    if u == username and p == password:
        print("Login Successful!\n")
        return True
    else:
        print("Invalid login credentials.\n")
        return False


# Main Program
if login():

    farm = Farm()

    while True:

        print("\n===== Digital Farm Assistant =====")
        print("1. Add Crop")
        print("2. View Crops")
        print("3. Add Worker")
        print("4. View Workers")
        print("5. Add Expense")
        print("6. View Expenses")
        print("7. Add Income")
        print("8. View Income")
        print("9. Calculate Profit")
        print("10. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            farm.add_crop()

        elif choice == "2":
            farm.view_crops()

        elif choice == "3":
            farm.add_worker()

        elif choice == "4":
            farm.view_workers()

        elif choice == "5":
            farm.add_expense()

        elif choice == "6":
            farm.view_expenses()

        elif choice == "7":
            farm.add_income()

        elif choice == "8":
            farm.view_income()

        elif choice == "9":
            farm.calculate_profit()

        elif choice == "10":
            print("Exiting program...")
            break

        else:
            print("Invalid choice! Try again.")