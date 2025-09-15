def get_valid_float(prompt, allow_zero=False, greater_than_zero=False,
                    error_non_numeric="Invalid input. Please enter a valid number.",
                    error_invalid=""):
    while True:
        try:
            value = float(input(prompt))
            if greater_than_zero and value <= 0:
                print(error_invalid)
                continue
            if not allow_zero and value < 0:
                print(error_invalid)
                continue
            return value
        except ValueError:
            print(error_non_numeric)


def get_valid_int(prompt, greater_than_zero=False,
                  error_non_numeric="Invalid input. Please enter a whole number.",
                  error_invalid=""):
    while True:
        value = input(prompt)
        if not value.isdigit():
            print(error_non_numeric)
            continue
        value = int(value)
        if greater_than_zero and value <= 0:
            print(error_invalid)
            continue
        return value


def loan_calculator():
    while True:
        # Principal
        principal = get_valid_float(
            "Enter principal amount: ",
            greater_than_zero=True,
            error_non_numeric="Invalid input. Please enter a valid number.",
            error_invalid="Principal amount must be greater than 0. Please try again."
        )

        # Interest Rate
        interest_rate = get_valid_float(
            "Enter annual interest rate (%): ",
            allow_zero=True,
            error_non_numeric="Invalid input. Please enter a valid number.",
            error_invalid="Interest rate cannot be negative. Please try again."
        )

        # Duration (months)
        duration = get_valid_int(
            "Enter loan duration in months: ",
            greater_than_zero=True,
            error_non_numeric="Invalid input. Please enter a whole number.",
            error_invalid="Loan duration must be at least 1 month. Please try again."
        )

        print("\n--- Loan Summary ---")
        print(f"Total Amount Borrowed: {principal:.2f}")
        print(f"Loan Duration: {duration} months\n")

        monthly_principal = principal / duration
        remaining_balance = principal
        total_interest = 0

        for month in range(1, duration + 1):
            monthly_interest = (remaining_balance + monthly_principal) * (interest_rate / 100)
            monthly_due = monthly_principal + monthly_interest
            remaining_balance -= monthly_principal
            if remaining_balance < 0:  # prevent negative balance rounding issue
                remaining_balance = 0

            total_interest += monthly_interest

            print(f"Month {month}:")
            print(f"  Principal Payment: {monthly_principal:.2f}")
            print(f"  Interest Rate: {interest_rate:.2f}%")
            print(f"  Monthly Interest: {monthly_interest:.2f}")
            print(f"  Monthly Due: {monthly_due:.2f}")
            print(f"  Remaining Balance: {remaining_balance:.2f}\n")

        total_amount_to_pay = principal + total_interest

        print("--- Loan Final Summary ---")
        print(f"Total Gain Interest: {total_interest:.2f}")
        print(f"Total Amount to Pay: {total_amount_to_pay:.2f}")

        # Process another loan?
        while True:
            again = input("\nWould you like to calculate another loan? (Y/N): ").strip().upper()
            if again == "Y":
                print("\nStarting new loan calculation...\n")
                break
            elif again == "N":
                print("Exiting program. Thank you!")
                return
            else:
                print("Invalid input, please type Y or N.")


# Run program
loan_calculator()