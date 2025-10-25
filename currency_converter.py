import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.environ["API_KEY"]

def currency_converter(from_currency, to_currency, amount):
    url = f"https://v6.exchangerate-api.com/v6/{API_KEY}pair/{from_currency}/{to_currency}/{amount}"
    headers = {
        "apikey": API_KEY
    }
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        data = response.json()
        return data["conversion_result"]
    else:
        return None
    
def main():
    """Main function to run the currency converter."""
    print("Welcome to the currency converter!")
    print("Enter 'exit' anytime to quit.")

    while True:
        try:
            # 1. Get user Input
            amount_str = input("\nEnter amount to convert: ").lower()
            if amount_str == 'exit':
                break

            amount = float(amount_str)
            from_currency = input("From currency (e.g., USD): ").upper()
            if from_currency.lower() == 'exit':
                break

            to_currency = input("To currency (e.g., INR): ").upper()
            if to_currency.lower() == 'exit':
                break

            # Call your Function
            print(f"Converting {amount} {from_currency} to {to_currency}...")
            result = currency_converter(from_currency, to_currency, amount)

            # 3. Print the result
            if result is not None:
                print(f"Result: {result} {to_currency}")
            else:
                print("Error: Could not perform conversion. Check currencies or API keys.")
        except ValueError:
            print("Invalid input. Amount must be a number.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
    
    print("\nGoodbye! Have a great day!")

if __name__ == "__main__":
    main()