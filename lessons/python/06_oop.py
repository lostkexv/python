"""Lesson 06: classes, encapsulation, inheritance, composition and polymorphism."""

from abc import ABC, abstractmethod


class Account(ABC):
    """An abstract account that defines the shared account interface."""

    def __init__(self, owner: str, opening_balance: float = 0.0) -> None:
        if not owner.strip():
            raise ValueError("Account owner cannot be empty.")
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self.owner = owner.strip()
        self.__balance = float(opening_balance)

    @property
    def balance(self) -> float:
        """Read-only public view of the private balance."""
        return self.__balance

    def deposit(self, amount: float) -> float:
        """Add a positive amount and return the updated balance."""
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.__balance += amount
        return self.__balance

    def _withdraw(self, amount: float) -> float:
        """Shared protected withdrawal implementation for subclasses."""
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.__balance:
            raise ValueError("Insufficient funds.")
        self.__balance -= amount
        return self.__balance

    @abstractmethod
    def withdraw(self, amount: float) -> float:
        """Withdraw according to the account's own rules."""
        raise NotImplementedError

    def __str__(self) -> str:
        return f"{self.owner}: balance {self.balance:.2f}"


class SavingsAccount(Account):
    """A simple savings account with a small minimum balance."""

    def __init__(self, owner: str, opening_balance: float = 0.0, minimum: float = 0.0) -> None:
        super().__init__(owner, opening_balance)
        if minimum < 0 or opening_balance < minimum:
            raise ValueError("Opening balance must meet the minimum balance.")
        self.minimum = minimum

    def withdraw(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if self.balance - amount < self.minimum:
            raise ValueError("This withdrawal would go below the minimum balance.")
        return self._withdraw(amount)


class Wallet:
    """A small object used to demonstrate composition."""

    def __init__(self, currency: str = "INR") -> None:
        self.currency = currency

    def format_amount(self, amount: float) -> str:
        return f"{self.currency} {amount:,.2f}"


def print_account_summary(account: Account, wallet: Wallet) -> str:
    """Accept any Account subtype: this is polymorphism."""
    return f"{account.owner} has {wallet.format_amount(account.balance)}"


def main() -> None:
    account = SavingsAccount("Avery", 1500, minimum=200)
    account.deposit(250)
    account.withdraw(300)
    print(account)
    print(print_account_summary(account, Wallet()))


if __name__ == "__main__":
    main()
