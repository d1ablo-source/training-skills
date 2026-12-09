from typing import TypedDict, Callable, TypeVar, Generic

def calculate_average(numbers: list[int]) -> float:
    return sum(numbers) / len(numbers)

users = {
    1: "Alex",
    2: "Max",
    3: "John"
}

def find_user(user_id: int) -> str | None:
    return users.get(user_id)


def process_data(value: int | str | float) -> str:
    string_value = str(value)
    return string_value

class Product(TypedDict):
    id: int
    name: str
    price: float
    is_available: bool

product: Product = {"id": 1,
                     "name": "chair",
                     "price": 1000.99,
                     "is_available":True}


def calculate(a: int, b: int, operation: Callable[[int, int], int]) -> int:
    return operation(a, b)


def multiply(a: int, b: int) -> int:
    return a * b

def substract(a: int, b: int) -> int:
    return a - b

result1 = calculate(100, 123, multiply)
result2 = calculate(100, 123, substract)


T = TypeVar("T")

def get_last(items: list[T]) -> T:
    return items[-1]


class Box(Generic[T]):
    def __init__(self, value: T):
        self.value = value

    def get_value(self) -> T:
        return self.value

number_box = Box[int](1)
tag_of_box = Box[str]("Box")

print(calculate_average([1, 2, 4, 5]))
print(find_user(2), find_user(4))
print(process_data(0.5))
print(product)
print(result1, result2)
print(get_last([1, 2, 3, 1.0234, "Ruslan"]))

print(number_box.get_value(), tag_of_box.get_value())