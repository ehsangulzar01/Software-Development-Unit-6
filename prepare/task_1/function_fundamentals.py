"""Unit 6 Prepare - Task 1: Examples of reusable Python functions with parameters and return values."""

import sys


def calculate_final_price(price: float, discount_percent: float, tax_rate: float = 0.05) -> float:
    """Return the final price after applying a discount and sales tax."""
    discounted_price = price * (1 - discount_percent / 100)
    return discounted_price * (1 + tax_rate)


def format_welcome_message(name: str, course: str = "Software Development") -> str:
    """Return a standardized welcome message for a student."""
    return f"Welcome, {name}! You are enrolled in {course}."


def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert a temperature from Celsius to Fahrenheit."""
    return (celsius * 9 / 5) + 32


def main() -> None:
    """Demonstrate calling reusable functions with different arguments."""
    print("=== Unit 6 Prepare: Function Fundamentals ===")

    for item_name, price, discount in [("Laptop", 1200.0, 10.0), ("Headphones", 80.0, 15.0)]:
        final_price = calculate_final_price(price, discount)
        print(f"{item_name}: original ${price:.2f}, after {discount:g}% off + tax = ${final_price:.2f}")

    print(format_welcome_message("Ehsan"))
    print(format_welcome_message("Ali", "Python Programming"))

    for temp_c in (0.0, 25.0, 37.0):
        temp_f = celsius_to_fahrenheit(temp_c)
        print(f"{temp_c:g}°C = {temp_f:.1f}°F")

    if sys.stdin.isatty():
        input("\nPress Enter to exit...")


if __name__ == "__main__":
    main()
