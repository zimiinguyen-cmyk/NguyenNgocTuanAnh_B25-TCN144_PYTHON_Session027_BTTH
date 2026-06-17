from abc import ABC, abstractmethod

class BaseAccount(ABC):
    bank_name = "Vietcombank"

    def __init__(self, account_number, owner_name):
        self.account_number = account_number
        self.owner_name = owner_name
        self.__balance = 0

    @property
    def balance(self):
        return self.__balance

    def _set_balance(self, amount):
        self.__balance = amount

    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and len(account_number) == 10

    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass

    def __add__(self, other):
        if not isinstance(other, BaseAccount):
            return NotImplemented
        return self.balance + other.balance

    def __lt__(self, other):
        if not isinstance(other, BaseAccount):
            return NotImplemented
        return self.balance < other.balance

class SavingsAccount(BaseAccount):
    def __init__(self, account_number, owner_name, interest_rate):
        super().__init__(account_number, owner_name)
        self.interest_rate = interest_rate

    def deposit(self, amount):
        self._set_balance(self.balance + amount)

    def withdraw(self, amount):
        fee = amount * 0.02
        total = amount + fee

        if total > self.balance:
            print("Không đủ số dư")
            return

        self._set_balance(self.balance - total)

    def apply_interest(self):
        interest = self.balance * self.interest_rate
        self._set_balance(self.balance + interest)

    def display_info(self):
        print(f'STK: {self.account_number} | Tên: {self.owner_name} | Loại: Savings | Số dư: {self.balance:,.0f}')

class CreditAccount(BaseAccount):
    def __init__(self, account_number, owner_name, credit_limit):
        super().__init__(account_number, owner_name)
        self.credit_limit = credit_limit

    def deposit(self, amount):
        self._set_balance(self.balance + amount)

    def withdraw(self, amount):
        new_balance = self.balance - amount

        if new_balance < -self.credit_limit:
            print("Vượt quá hạn mức thấu chi cho phép")
            return

        self._set_balance(new_balance)

    def display_info(self):
        print(f'STK: {self.account_number} | Tên: {self.owner_name} | Loại: Credit | Số dư: {self.balance:,.0f}')

class DigitalPremiumMixin:
    def cashback_reward(self, amount):
        if amount > 5000000:
            cashback = amount * 0.01
            self.deposit(cashback)
            print(f'Hoàn tiền: {cashback:,.0f} VND')

class HybridAccount(SavingsAccount,DigitalPremiumMixin):
    def display_info(self):
        print(f'STK: {self.account_number} | Tên: {self.owner_name} | Loại: Hybrid | Số dư: {self.balance:,.0f}')

class VNPayGateway:
    def execute_pay(self, account, amount):
        account.withdraw(amount)

class ViettelMoneyGateway:
    def execute_pay(self, account, amount):
        account.withdraw(amount)

def process_payment(payment_gateway,account,amount):
    try:
        payment_gateway.execute_pay(account,amount)
        print("Thanh toán thành công")
    except AttributeError:
        print("Cổng thanh toán không hợp lệ")
accounts = []

def create_account():
    print('''
1. Savings Account
2. Credit Account
3. Hybrid Account
''')

    account_type = input("Chọn loại tài khoản: ")

    account_number = input("Nhập số tài khoản: ")

    if not BaseAccount.validate_account_number(account_number):
        print("Số tài khoản không hợp lệ")
        return

    owner_name = input("Nhập tên chủ tài khoản: ")
    if account_type == "1":
        interest_rate = float(input("Nhập lãi suất: "))

        account = SavingsAccount(account_number,owner_name,interest_rate)

    elif account_type == "2":
        credit_limit = float(input("Nhập hạn mức: "))
        account = CreditAccount(account_number,owner_name,credit_limit)

    elif account_type == "3":
        interest_rate = float(input("Nhập lãi suất: "))
        account = HybridAccount(account_number,owner_name,interest_rate)

    else:
        print("Loại tài khoản không hợp lệ")
        return
    accounts.append(account)
    print("Mở tài khoản thành công")

def display_accounts():
    print("--- DANH SÁCH TÀI KHOẢN ---")
    for account in accounts:
        account.display_info()

def apply_interest_all():
    print("--- TÍNH LÃI ---")
    for account in accounts:
        if isinstance(account,SavingsAccount):
            account.apply_interest()
            print(f'{account.account_number} | {account.balance:,.0f} VND')

def compare_accounts():
    if len(accounts) < 2:
        print("Cần ít nhất 2 tài khoản")
        return
    account_a = accounts[0]
    account_b = accounts[1]
    print(f'Tổng số dư: {account_a + account_b:,.0f} VND')
    print(f'A < B : {account_a < account_b}')


def main():
    while True:

        choice = input('''
===== VIETCOMBANK DIGIBANK =====
1. Mở tài khoản
2. Xem danh sách tài khoản
3. Tính lãi
4. So sánh tài khoản
5. Thoát
===============================
Chọn chức năng: ''')

        match choice:

            case '1':
                create_account()

            case '2':
                display_accounts()

            case '3':
                apply_interest_all()

            case '4':
                compare_accounts()

            case '5':
                print(
                    "Thoát chương trình"
                )
                break

            case _:
                print(
                    "Lựa chọn không hợp lệ"
                )
if __name__ == "__main__":
    main()