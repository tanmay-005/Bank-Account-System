class InsufficientFundsError(Exception):
    """Custom exception raised when a withdrawal amount exceeds the available balance."""
    pass

class Account:
    def __init__(self,owner, initial_balance=0):
        self.owner = owner
        self.__balance = initial_balance
        self.__history = []  # To keep track of transactions


    @property
    def balance(self):
            return self.__balance

    def deposit(self, amount):
        if amount < 0:
            raise ValueError("Deposit amount cannot be negative.")
        self.__balance += amount
        self.__history.append(f"Deposited: {amount}")


    def withdraw(self, amount):
        if amount < 0:
            raise ValueError("Withdrawal amount cannot be negative.")
        if amount > self.__balance:
            raise InsufficientFundsError(
                f"Cannot withdraw {amount}. Available balance is {self.__balance}."
            )
        self.__balance -= amount
        self.__history.append(f"Withdrew: {amount}")

    def statement(self):
        print(f"--- Statement for {self.owner} ---")
        for entry in self.__history:
            print(entry)
        print(f"Current Balance: {self.__balance}")

def main():
    acc = Account("Alice", 1000)
    acc.deposit(500)

    try:
        acc.withdraw(2000)
    except InsufficientFundsError as e:
        print("Error:", e)
    acc.withdraw(300)
    acc.statement()

    try:
        acc.balance = 999999
    except AttributeError as e:
        print("Blocked direct write:",e)

if __name__ == "__main__":
    main()
