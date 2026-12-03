
class insuficientFundsError(Exception):
    pass
class DailyLimitError(Exception):
    pass

# dictionary

account = {
    "ownwer" : "your name",
    "balance" : 50000,
    "history" : []
}

def transfer_money(account, recipient, amount):
    if amount <= 0:
        raise ValueError("Amount must be greater than $0.")
    if amount > 20000:
        raise DailyLimitError("single transfer limit is $20000.")
    if amount > account["balance"]:
        raise insuficientFundsError("Insufficient funds for this transfer.")

    account["balance"] -= amount
    account["history"].append("")