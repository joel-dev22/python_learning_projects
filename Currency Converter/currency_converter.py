#Currency Converter
#1. Store the currencies in a dictionary
#2. Get the amount from the user.
#3. Get the source and destination currencies from the user.
#4. Convert the source currency to inr.
#5. Convert the result of step 4 into the target currency.
#6. Print the result.



#Store the currency.
inr_rates = {
    'INR': 1.0,
    'USD': 92.26,
    'EUR': 100.96,
    'CAD': 64.79,
    'GBP': 120.58,
    'AED': 25.23
}

#Getting the amount from User

def get_amount():
    while True:
        try:
            amount = float(input("Enter the amount: "))
        except ValueError:
            print("Please enter a number.")
            continue

        if amount > 0:
            return amount
        print("Please enter a positive number greater than zero.")

def get_currency(label):
    options = '/'.join(inr_rates)
    while True:
        user_choice_curr = input(f"{label} currency: {options}. Choose one: ").upper().strip()
        if user_choice_curr in inr_rates:
            return user_choice_curr
        print(f"{label} currency is not supported. Kindly choose one from the Option.")

def main():
    while True:
        amount = get_amount()
        source = get_currency("Source")
        target = get_currency("Target")

        while source == target:
            print("Target currency must be different from source currency.")
            target = get_currency("Target")

        amount_in_inr = amount * inr_rates[source]
        result = amount_in_inr / inr_rates[target]

        print(f"{amount:,.2f} {source} = {result:,.2f} {target}")


        while True:
            convert_again = input("Convert again? (Y/N): ").upper().strip()
            if convert_again in ('Y', 'N'):
                break
            print("Please type Y or N.")

        if convert_again == 'N':
            print("Thanks for using our service!")
            break

if __name__ == "__main__":
    main()
