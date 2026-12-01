# bank_account.py

def create_account(name, opening_balance=0):

    #
    # Luis Cordeiro
    # I implemented the non zero balance and transaction append
    #

    acct = {
        "name": name,
        # store integer balance
        "balance": opening_balance,
        # transaction list
        "transactions": [],
    }
    
    if opening_balance != 0:
        # record transaction
        acct["transactions"].append(("opening_balance", opening_balance))
    
    return acct

def deposit(account, amount):

    #
    # Luis Cordeiro
    # I implemented the amount validaton (needs to be positive)
    # and the actual amount and transaction append to the account
    #

    if amount <= 0:
        raise ValueError("Deposit amount must be positive")


    account["balance"] += amount
    account["transactions"].append(("deposit", amount))


def withdraw(account, amount):
    
    #
    # Luis Cordeiro
    # I implemented the amount validaton (needs to be positive and
    # less than or equal to balance). And the actual balance calculation
    #
    
    if amount <= 0:
        raise ValueError("Withdraw amount must be positive")
    
    if amount > account["balance"]:
        raise ValueError("Insufficient funds for withdrawal")

    account["balance"] -= amount
    account["transactions"].append(("withdraw", amount))
    

def transfer(from_account, to_account, amount):

    #
    # Luis Cordeiro
    # Do validations for both accounts and the amount,
    # then transfer the amount
    # 

    if not isinstance(from_account, dict) or not isinstance(to_account, dict):
        raise ValueError("Both accounts must be valid account dictionaries")

    if amount <= 0:
        raise ValueError("Transfer amount must be positive")

    if amount > from_account["balance"]:
        raise ValueError("Insufficient funds for transfer")


    # validations done, let's transfer the amounts
    from_account["balance"] -= amount
    to_account["balance"] += amount
    from_account["transactions"].append(("transfer_out", amount))
    to_account["transactions"].append(("transfer_in", amount))

    return True # transfer successful


def account_str(account):
  
    #
    # Luis Cordeiro
    # Create a string out of a dictionary.
    # 

    return str(account)
