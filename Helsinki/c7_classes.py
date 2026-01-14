class BankAccount:
    def __init__(self, balance: float, owner: str):
        self.balance = balance
        self.owner = owner


peters_account = BankAccount(5, "peter python")
peters_account.owner = "Peter Python"
peters_account.balance = 15.0

print(peters_account.owner)
print(peters_account.balance)


# this function creates a new bank account object and returns it
def open_account(name: str):
    new_account = BankAccount(0, name)
    return new_account


# this function adds the amount passed as an argument to the balance of the bank account also passed as an argument
def deposit_money_on_account(account: BankAccount, amount: int):
    account.balance += amount


peters_account = open_account("Peter Python")
print(peters_account.balance)

deposit_money_on_account(peters_account, 500)

print(peters_account.balance)
