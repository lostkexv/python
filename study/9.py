# OBJECT-ORIENTED PROGRAMMING (OOP)
# A class is a blueprint. An object is an instance created from that blueprint.

# 1. CLASSES, OBJECTS, ATTRIBUTES AND METHODS

class Person:
    def __init__(self, name, age):
        self.name = name  # Instance attribute.
        self.age = age

    def greet(self):
        return f"Hello, my name is {self.name} and I am {self.age}."


person = Person("Alex", 18)
print(person.greet())

# 2. INHERITANCE AND METHOD OVERRIDING
# A child class can reuse and specialise behaviour from a parent class.

class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} makes a sound."


class Dog(Animal):
    def speak(self):
        return f"{self.name} says woof!"


class Cat(Animal):
    def speak(self):
        return f"{self.name} says meow!"


dog = Dog("Buddy")
cat = Cat("Mochi")
print(dog.speak())
print(cat.speak())

# 3. super()
# super() lets a child class call behaviour from its parent class.

class Bird(Animal):
    def __init__(self, name, can_fly=True):
        super().__init__(name)  # Reuse Animal's constructor.
        self.can_fly = can_fly

    def describe(self):
        parent_description = super().speak()
        flight_status = "can fly" if self.can_fly else "cannot fly"
        return f"{parent_description} It {flight_status}."


bird = Bird("Pip", can_fly=True)
print(bird.describe())

# 4. ENCAPSULATION
# A leading double underscore triggers name mangling. It is not absolute security;
# it helps avoid accidental access and name collisions.

class BankAccount:
    def __init__(self, owner, opening_balance=0):
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self.owner = owner
        self.__balance = opening_balance

    @property
    def balance(self):
        """Provide read-only access to the current balance."""
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self.__balance += amount
        return self.__balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")
        if amount > self.__balance:
            raise ValueError("Insufficient funds.")
        self.__balance -= amount
        return self.__balance


account = BankAccount("Alex", 500)
account.deposit(100)
account.withdraw(50)
print("Account balance:", account.balance)

# 5. DECORATORS
# A decorator wraps a function to add behaviour without rewriting that function.

from functools import wraps


def log_function_call(original_function):
    @wraps(original_function)
    def wrapper(*args, **kwargs):
        print(f"Calling {original_function.__name__}")
        return original_function(*args, **kwargs)
    return wrapper


@log_function_call
def display_message(message):
    print(message)


display_message("Decorators can add reusable behaviour.")

# 6. CLASS METHODS AND STATIC METHODS

class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    @classmethod
    def from_fahrenheit(cls, fahrenheit):
        """Alternative constructor: create a Temperature from Fahrenheit."""
        celsius = (fahrenheit - 32) * 5 / 9
        return cls(celsius)

    @staticmethod
    def is_freezing(celsius):
        """A helper that does not need an instance or class state."""
        return celsius <= 0


temperature = Temperature.from_fahrenheit(68)
print("Celsius:", round(temperature.celsius, 2))
print("Is freezing:", Temperature.is_freezing(temperature.celsius))

# PRACTICE:
# 1. Create a Car class with brand, model and a describe() method.
# 2. Create an ElectricCar class that inherits from Car and uses super().
# 3. Add a property that validates a value before changing it.
# 4. Create a decorator that counts how many times a function is called.
# 5. Explain the difference between inheritance and composition.
