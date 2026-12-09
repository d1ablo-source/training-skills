class AccountError(Exception):
    """Базовое исключение для операций со счётом."""


class IncorrectAmountError(AccountError):
    """Некорректная сумма операции."""


class InsufficientFundsError(AccountError):
    """Недостаточно средств на счёте."""

class Account:
    def __init__(self, balance):
        if balance < 0:
            raise IncorrectAmountError("The opening balance cannot be negative")
        self.__balance = balance

    @property
    def balance(self) -> float:
        return self.__balance
    
    def deposit(self, amount: float) -> float:
        if amount > 0:
            self.__balance += amount
            return self.__balance
        raise IncorrectAmountError("The deposit amount must be greater than zero")
    

    def withdraw(self, amount):
        if amount <= 0:
            raise IncorrectAmountError("The write-off amount must be greater than zero")
        if amount > self.__balance:
            raise InsufficientFundsError("Insufficient funds in the account")        
        self.__balance -= amount
        return self.__balance


# 1. Ошибка при создании счёта с отрицательным балансом -> IncorrectAmountError
try:
    bad_acc = Account(-100)
except IncorrectAmountError as e:
    print("Поймана ошибка создания счёта:", e)

acc = Account(1000)

# 2. Ошибка при некорректной сумме пополнения -> IncorrectAmountError
try:
    acc.deposit(-50)
except IncorrectAmountError as e:
    print("Поймана ошибка пополнения:", e)

# 3. Ошибка при некорректной сумме снятия (например, 0) -> IncorrectAmountError
try:
    acc.withdraw(0)
except IncorrectAmountError as e:
    print("Поймана ошибка суммы снятия:", e)

# 4. Ошибка при нехватке средств -> InsufficientFundsError
try:
    acc.withdraw(5000)
except InsufficientFundsError as e:
    print("Поймана ошибка нехватки средств:", e)