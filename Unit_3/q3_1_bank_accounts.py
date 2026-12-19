# Name: Ankit Kumar
# ERP: RU-25-10211
# Unit: 3 | Question Number: 3.1
# Multi-Account Banking Application
import math


class BankAccount:
    total_accounts = 0
    bank_interest_rate = 3.5

    def __init__(self, account_number, name):
        if not self.is_valid_account_number(account_number):
            raise ValueError('Account number must contain exactly six digits.')
        self._account_number = account_number
        self.name = name
        self.__balance = 0.0
        self.history = []
        BankAccount.total_accounts += 1

    @staticmethod
    def is_valid_account_number(account_number):
        return len(account_number) == 6 and all(ch in '0123456789' for ch in account_number)

    @staticmethod
    def valid_amount(amount):
        return math.isfinite(amount) and round(amount, 2) > 0

    @classmethod
    def update_interest_rate(cls, rate):
        if not math.isfinite(rate) or not 0 <= rate <= 100:
            raise ValueError('Enter an interest rate from 0 to 100.')
        cls.bank_interest_rate = rate

    def deposit(self, amount):
        if not self.valid_amount(amount):
            raise ValueError('Enter a positive amount of at least 0.01.')
        amount = round(amount, 2)
        if not math.isfinite(self.__balance + amount):
            raise ValueError('The new balance would be too large.')
        self.__balance = round(self.__balance + amount, 2)
        self.history.append(f'Deposit: +{amount:.2f}')

    def withdraw(self, amount):
        if not self.valid_amount(amount):
            raise ValueError('Enter a positive amount of at least 0.01.')
        amount = round(amount, 2)
        if amount > self.__balance:
            raise ValueError('Insufficient funds. Nothing was withdrawn.')
        self.__balance = round(self.__balance - amount, 2)
        self.history.append(f'Withdrawal: -{amount:.2f}')

    def transfer(self, target, amount):
        if target is self:
            raise ValueError('Choose another account for the transfer.')
        if not self.valid_amount(amount):
            raise ValueError('Enter a positive amount of at least 0.01.')
        amount = round(amount, 2)
        if amount > self.__balance:
            raise ValueError('Insufficient funds. Nothing was transferred.')
        if not math.isfinite(target.__balance + amount):
            raise ValueError('The destination balance would be too large.')
        self.__balance = round(self.__balance - amount, 2)
        target.__balance = round(target.__balance + amount, 2)
        self.history.append(f'Transfer to {target._account_number}: -{amount:.2f}')
        target.history.append(f'Transfer from {self._account_number}: +{amount:.2f}')

    def display(self):
        print(f'Account {self._account_number} | {self.name} | Balance: {self.__balance:.2f}')
        print('Transaction history:')
        if not self.history:
            print('No transactions.')
        for entry in self.history:
            print(' ', entry)


def get_account(accounts, prompt):
    number = input(prompt).strip()
    if number not in accounts:
        raise ValueError('Account not found.')
    return accounts[number]


def main():
    accounts = {}
    while True:
        print('\n1. Create account\n2. Deposit\n3. Withdraw\n4. Transfer')
        print('5. Account statement\n6. Update interest rate\n7. Bank summary\n0. Exit')
        choice = input('Choose an option: ').strip()
        if choice == '0':
            break
        try:
            if choice == '1':
                number = input('Six-digit account number: ').strip()
                name = input('Account holder name: ').strip()
                if number in accounts or not name:
                    raise ValueError('Use a new account number and enter a name.')
                accounts[number] = BankAccount(number, name)
                print('Account created.')
            elif choice in ('2', '3'):
                account = get_account(accounts, 'Account number: ')
                amount = float(input('Amount: '))
                if choice == '2':
                    account.deposit(amount)
                else:
                    account.withdraw(amount)
                print('Transaction recorded.')
            elif choice == '4':
                source = get_account(accounts, 'From account: ')
                target = get_account(accounts, 'To account: ')
                source.transfer(target, float(input('Amount: ')))
                print('Transfer complete.')
            elif choice == '5':
                get_account(accounts, 'Account number: ').display()
            elif choice == '6':
                BankAccount.update_interest_rate(float(input('Annual interest rate (%): ')))
                print('Interest rate updated.')
            elif choice == '7':
                print(f'Total accounts: {BankAccount.total_accounts}')
                print(f'Annual interest rate: {BankAccount.bank_interest_rate:.2f}%')
            else:
                print('Invalid option.')
        except ValueError as error:
            print('Error:', error)


if __name__ == '__main__':
    main()
