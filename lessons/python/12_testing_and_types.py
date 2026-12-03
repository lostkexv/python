"""Lesson 12: type hints, validation and functions that are easy to test."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Product:
    """A small immutable product record."""
    name: str
    price: float

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("Product name cannot be empty.")
        if self.price < 0:
            raise ValueError("Product price cannot be negative.")


def calculate_subtotal(products: list[Product]) -> float:
    """Calculate the total price before any discount or tax."""
    return sum(product.price for product in products)


def apply_discount(subtotal: float, percentage: float) -> float:
    """Apply a percentage discount between zero and one hundred."""
    if subtotal < 0:
        raise ValueError("Subtotal cannot be negative.")
    if not 0 <= percentage <= 100:
        raise ValueError("Discount must be between 0 and 100.")
    return subtotal * (1 - percentage / 100)


def main() -> None:
    basket = [Product("Notebook", 80), Product("Pen", 20), Product("Folder", 50)]
    subtotal = calculate_subtotal(basket)
    print(f"Subtotal: {subtotal:.2f}")
    print(f"After 10% discount: {apply_discount(subtotal, 10):.2f}")


if __name__ == "__main__":
    main()
