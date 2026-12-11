import time
from collections import Counter
from contextlib import contextmanager
from dataclasses import dataclass
from functools import wraps
import os

def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"Время исполнения: {time.perf_counter() - start}")
        return result
    return wrapper

def frequency(s: list[str]) -> Counter:
    counter = Counter()
    for words in s:
        w = (words.lower().split())
        for x in w:
            counter[x] += 1
    return counter
@timer
def frequency_without_counter(s: list[str]) -> dict:
    counts = {}
    for word in s:
        xs = word.lower().split()
        for x in xs:
            counts[x] = counts.get(x, 0) + 1
    return counts

s = ["Привет меня зовут руслан", "привет меня зовут лев"]
print(frequency_without_counter(s))
print(frequency(s))


def asd(task: str, list_tasks: list = []) -> list[str]:
    list_tasks.append(task)
    return list_tasks



print(asd('соснуть хуйца'))
print(asd('лизнуть пиздёнку'))


def read_file(path: str):
    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            if "," in line.strip():
                yield line

gen = read_file("test_file.txt")

for l in gen:
    print(l)

class BalanceError(Exception):
    """Некорректный баланс"""
    pass

class AmountError(Exception):
    """Некорректная сумма"""
    pass

class InsufficientFundsError(Exception):
    """Недостаточно средств"""
    pass

@dataclass
class Account:
    def __init__(self, balance: float | int) -> None:
        self.__balance = balance
        if self.__balance < 0:
            raise BalanceError("Отрицательный баланс")

    def deposit(self, amount: float | int) -> float | int:
        if amount <= 0:
            raise AmountError("Некорректная сумма")
        self.__balance += amount
        return self.__balance

    def withdraw(self, amount: float | int) -> float | int:
        if amount <= 0:
            raise AmountError("Некорректная сумма")
        if amount > self.__balance:
            raise InsufficientFundsError("Недостаточно средств")
        self.__balance -= amount
        return self.__balance

    def get_balance(self):
        return self.__balance

user = Account(4200)
user.deposit(2500)
user.withdraw(100)
print(user.get_balance())


@contextmanager
def change_dir(path: str):
    old_dir = os.getcwd()
    os.chdir(path)
    try:
        yield
    finally:
        os.chdir(old_dir)

print("До:", os.getcwd())
with change_dir("/tmp"):
    print("Внутри:", os.getcwd())
print("После:", os.getcwd())


items = [1, 2, 3]
class TransactionList:
    def __init__(self, items_l: list) -> None:
        self.items = items_l
    def __enter__(self):
        self.temp = self.items.copy()
        return self.temp
    def __exit__(self, exc_type, exc_val, tb) -> bool:
        if exc_type is None:
            self.items[:] = self.temp
        return False

with TransactionList(items) as temp:
    temp.append(4)
# items теперь [1, 2, 3, 4]

try:
    with TransactionList(items) as temp:
        temp.append(5)
        raise ValueError("Что-то пошло не так")
except ValueError:
    pass
# items остался [1, 2, 3, 4]
хуй
хуй
хуй
хуй
хуй
хуй
хуй