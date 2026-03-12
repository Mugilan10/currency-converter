import requests
try:
    amount = int(input("Enter the amount(without the currency): "))
    source_currency = input("Enter the currency(abbreviated) to convert: ")
    destination_currency = input("Enter the currency(abbreviated) to convert to: ")
    response = requests.get(f"https://open.er-api.com/v6/latest/{source_currency}")
    currency = response.json()
    if destination_currency.upper() in currency['rates']:
        rate = currency['rates'][destination_currency.upper()]
        converted_amount = rate * amount
        print(f"The amount is : {converted_amount} {destination_currency.upper()}")
    else:
        print("Invalid Currency")

except requests.exceptions.ConnectionError:
    print("Connection error")