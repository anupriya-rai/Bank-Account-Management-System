class BankAccount:
    """Educational bank account model. Not for real banking use."""
    def __init__(self, account_no, customer_name, account_type, balance=0.0, status="Active"):
        self.account_no = str(account_no)
        self.customer_name = customer_name
        self.account_type = account_type
        self.balance = float(balance)
        self.status = status

    def deposit(self, amount):
        amount = float(amount)
        if self.status != "Active":
            return False, "Account is not active."
        if amount <= 0:
            return False, "Amount must be greater than zero."
        self.balance += amount
        return True, f"₹{amount:,.2f} deposited successfully."

    def withdraw(self, amount):
        amount = float(amount)
        if self.status != "Active":
            return False, "Account is not active."
        if amount <= 0:
            return False, "Amount must be greater than zero."
        if amount > self.balance:
            return False, "Insufficient balance."
        self.balance -= amount
        return True, f"₹{amount:,.2f} withdrawn successfully."

    def check_balance(self):
        return self.balance
