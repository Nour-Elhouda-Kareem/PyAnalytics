import csv

def load_expenses(path):
    expenses = []
    with open(path, 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            row['amount'] = float(row['amount'])
            expenses.append(row)
    return expenses

def total_spent(expenses):
    total = 0
    for row in expenses:
        total += row['amount']
    return total

def totals_by_category(expenses):
    totals ={}
    for row in expenses:
        category = row['category']
        amount = row['amount']
        totals[category] = totals.get(category, 0) + amount
    return totals

def biggest_expense(expenses):
    if not expenses:
        return None
    biggest = expenses[0]
    for row in expenses:
        if row['amount'] > biggest['amount']:
            biggest = row
    return biggest

def show_all_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return

    print(f"{'Date':<12}|{'Category':<12}|{'Description':<20}|{'Amount':>8}")

    for row in expenses:
        print(f"{row['date']:<12}|{row['category']:<12}|{row['description']:<20}|{row['amount']:>8.2f}")
def main():
    expenses = load_expenses("data/expenses.csv")
    while True:
        print("1.Show all expenses")
        print("2.Show total spent")
        print("3.Show totals by category")
        print("4.Show biggest expense")
        print("5.Quit")
        
        choice = input("Enter the choice number:")
        match choice:
            case "1":
                show_all_expenses(expenses)
            case "2":
                print(f"Total: {total_spent(expenses):.2f}")
                
            case "3":
                totals = totals_by_category(expenses)

                if not totals:
                    print("No expenses found.")
                else:
                    print(f"{'Category':<12}|{'Amount':>8}")
                    for category, amount in totals.items():
                        print(f"{category:<12}|{amount:>8.2f}")       
           
            case "4":
                biggest = biggest_expense(expenses)
                if not biggest:
                    print("No expenses found.")
                else:
                    print(f"{'Date':<12}|{'Category':<12}|{'Description':<20}|{'Amount':>8}")
                    print(f"{biggest['date']:<12}|{biggest['category']:<12}|{biggest['description']:<20}|{biggest['amount']:>8.2f}")
                
            case "5":
                break
            
            case _:
                print("Invalid choice")

main()
