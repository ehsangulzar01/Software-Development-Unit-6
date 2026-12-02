# Unit 6 Prepare - Task 1: Exploring Python Functions

## 1. Real-World Scenarios Where Functions Streamline Repeated Actions

1. **Online Store Checkout Discounts**
   - *Repeated action:* Applying a discount percentage and sales tax to hundreds of products at checkout.
   - *How a function helps:* Instead of rewriting the discount and tax math for every item, a single `calculate_final_price(price, discount_percent, tax_rate)` function takes the inputs, computes the result once, and can be reused across the whole store.

2. **Automated Email or Notification Greetings**
   - *Repeated action:* Sending personalized welcome messages to new users, customers, or students.
   - *How a function helps:* A `format_welcome_message(name, role)` function guarantees consistent wording and formatting while changing only the parameters passed in.

3. **Weather App Temperature Conversion**
   - *Repeated action:* Converting Celsius readings to Fahrenheit across hourly, daily, and weekly forecasts.
   - *How a function helps:* A `celsius_to_fahrenheit(celsius)` function keeps the formula `(celsius * 9 / 5) + 32` in one place so updates or bug fixes only need to happen once.

4. **Bank ATM Balance & Withdrawal Validation**
   - *Repeated action:* Checking whether a requested withdrawal is valid and updating the remaining balance.
   - *How a function helps:* A `process_withdrawal(balance, amount)` function centralizes validation rules and returns the updated balance safely.

---

## 2. Fundamentals of Python Functions

- **Definition (`def`)**: A function is defined using the `def` keyword, followed by a descriptive name, parentheses `()`, and a colon `:`.
  ```python
  def greet(name: str) -> str:
      return f"Hello, {name}!"
  ```
- **Parameters vs. Arguments**:
  - *Parameters* are the variable names listed inside the parentheses in the function definition (e.g., `name`).
  - *Arguments* are the actual values passed when calling the function (e.g., `greet("Ehsan")`).
  - Functions can also define *default parameter values* (e.g., `tax_rate: float = 0.10`).
- **Return Values (`return`)**:
  - The `return` statement sends a computed result back to the caller and ends the function's execution.
  - Returning values (instead of only printing inside every function) makes functions easier to reuse, combine, and test.
