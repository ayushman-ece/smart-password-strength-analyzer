from collections import defaultdict


class ExpenseSplitter:
    def __init__(self):
        self.people = set()
        self.expenses = []

    def add_person(self, name):
        name = name.strip()

        if not name:
            print("Name cannot be empty.")
            return

        self.people.add(name)
        print(f"{name} added.")

    def add_expense(self, description, amount, paid_by):
        if paid_by not in self.people:
            print("Person not found.")
            return

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        self.expenses.append({
            "description": description,
            "amount": amount,
            "paid_by": paid_by
        })

        print("Expense added successfully.")

    def calculate_balances(self):
        balances = defaultdict(float)

        for person in self.people:
            balances[person] = 0.0

        for expense in self.expenses:
            amount = expense["amount"]
            payer = expense["paid_by"]

            share = amount / len(self.people)

            balances[payer] += amount

            for person in self.people:
                balances[person] -= share

        return balances

    def show_balances(self):
        balances = self.calculate_balances()

        print("\n--- BALANCES ---")

        for person, balance in balances.items():
            if balance > 0.01:
                print(f"{person} should receive ₹{balance:.2f}")
            elif balance < -0.01:
                print(f"{person} owes ₹{abs(balance):.2f}")
            else:
                print(f"{person} is settled.")

    def show_settlements(self):
        balances = self.calculate_balances()

        creditors = []
        debtors = []

        for person, balance in balances.items():
            if balance > 0.01:
                creditors.append([person, balance])
            elif balance < -0.01:
                debtors.append([person, abs(balance)])

        print("\n--- SETTLEMENTS ---")

        if not creditors and not debtors:
            print("Everyone is settled!")
            return

        i = 0
        j = 0

        while i < len(debtors) and j < len(creditors):
            debtor, debt = debtors[i]
            creditor, credit = creditors[j]

            payment = min(debt, credit)

            print(f"{debtor} pays {creditor} ₹{payment:.2f}")

            debtors[i][1] -= payment
            creditors[j][1] -= payment

            if debtors[i][1] < 0.01:
                i += 1

            if creditors[j][1] < 0.01:
                j += 1


def main():
    splitter = ExpenseSplitter()

    while True:
        print("\n===== EXPENSE SPLITTER =====")
        print("1. Add person")
        print("2. Add expense")
        print("3. Show balances")
        print("4. Show settlements")
        print("5. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            name = input("Enter name: ")
            splitter.add_person(name)

        elif choice == "2":
            description = input("Expense description: ")

            try:
                amount = float(input("Amount: "))
                paid_by = input("Paid by: ")

                splitter.add_expense(
                    description,
                    amount,
                    paid_by
                )

            except ValueError:
                print("Please enter a valid amount.")

        elif choice == "3":
            splitter.show_balances()

        elif choice == "4":
            splitter.show_settlements()

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()