# Name: Rashmaan Kaur Dhimaan
# Roll Number: RU-25-11132
# Unit: 3
# Question: 3.1
class BankAccount:
    total = 0
    interest_rate = 5
    def __init__(self, number):
        if not self.valid(number): raise ValueError('Invalid account number')
        self._number = number
        self.__balance = 0
        self.history = []
        BankAccount.total += 1
    @staticmethod
    def valid(number):
        return number.isdigit() and len(number) >= 4
    @classmethod
    def update_rate(cls, rate):
        cls.interest_rate = rate
    def deposit(self, amount):
        if amount <= 0: raise ValueError('Invalid amount')
        self.__balance += amount
        self.history.append(('deposit', amount))
    def withdraw(self, amount):
        if amount <= 0 or amount > self.__balance: raise ValueError('Invalid amount or insufficient funds')
        self.__balance -= amount
        self.history.append(('withdraw', amount))
    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
    def balance(self): return self.__balance
accounts = {}
while True:
    try:
        choice = input('1 create 2 deposit 3 withdraw 4 transfer 5 balance 6 rate 0 exit: ')
        if choice == '0': break
        if choice == '6':
            BankAccount.update_rate(float(input('Rate: ')))
            continue
        n = input('Account number: ')
        if choice == '1':
            if n in accounts: raise ValueError('Account exists')
            accounts[n] = BankAccount(n)
        elif choice == '2': accounts[n].deposit(float(input('Amount: ')))
        elif choice == '3': accounts[n].withdraw(float(input('Amount: ')))
        elif choice == '4':
            other = accounts[input('Destination: ')]
            accounts[n].transfer(other, float(input('Amount: ')))
        elif choice == '5': print(accounts[n].balance(), accounts[n].history)
        else: print('Invalid choice')
    except (ValueError, KeyError) as e: print('Error:', e)
