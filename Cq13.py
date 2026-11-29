class SavingsAccount:

    def __init__(self, account_id, balance=0.0, previous_balance=0.0, annual_interest_rate=0.0):
        # Initialize account attributes
        self.account_id = int(account_id)
        self.balance = float(balance)
        self.previous_balance = float(previous_balance)
        self.annual_interest_rate = float(annual_interest_rate)

    def set_interest_rate(self, new_rate):
        # Update the annual interest rate
        self.annual_interest_rate = float(new_rate)

    def get_monthly_interest_rate(self):
        # Convert annual percentage rate to a monthly decimal rate
        return (self.annual_interest_rate / 12.0) / 100.0

    def get_monthly_interest(self):
        # Calculate monthly interest from current balance
        return self.balance * self.get_monthly_interest_rate()

    def get_balance_change_percent(self):
        # Calculate percentage change from previous_balance to current balance
        if self.previous_balance == 0:
            return 0.0
        return ((self.balance - self.previous_balance) / self.previous_balance) * 100.0

    def withdraw(self, amount):
        # Withdraw funds only if sufficient balance is available
        amount = float(amount)
        if amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance -= amount

    def deposit(self, amount):
        # Add funds to the current balance
        amount = float(amount)
        self.balance += amount


def main():
    # id 1122, balance $20,000, previous balance $18,500, annual rate 4.5%
    account = SavingsAccount(
        account_id=1122,
        balance=20000.0,
        previous_balance=18500.0,
        annual_interest_rate=4.5,
    )

    # Withdraw $2,500
    account.withdraw(2500.0)

    # Deposit $3,000
    account.deposit(3000.0)

    # Print account id, current balance, monthly interest rate, monthly interest, and percentage change
    monthly_rate_percent = account.get_monthly_interest_rate() * 100.0
    monthly_interest = account.get_monthly_interest()
    balance_change_pct = account.get_balance_change_percent()

    print(f"Account ID: {account.account_id}")
    print(f"Current Balance: ${account.balance:,.2f}")
    print(f"Monthly Interest Rate: {monthly_rate_percent:.4f}%")
    print(f"Monthly Interest: ${monthly_interest:,.2f}")
    print(f"Balance Change (%): {balance_change_pct:.2f}%")


if __name__ == "__main__":
    main()