import requests
api_key = "764d89e4f874816778f542a3"

# url = f" https://v6.exchangerate-api.com/v6/{api_key}/latest/USD"
# requests = requests.get(url)
# data = response.JSON()
# print(dir(requests))
base_url = f" https://v6.exchangerate-api.com/v6/{api_key}/latest"

def convert(from_currency, to_currency , ammount):
    url = f"{base_url}/{from_currency}"
    response = requests.get(url)
    if response.status_code != 200:
        print("Erorr fetchng currency rates")
        return None
    data = response.json()
    if data["result"] != "success":
        print("Error fetching rates")
        return None
    rate = data["conversion_rates"][to_currency]
    conversion = ammount * rate
    return conversion
    
def run():
    print("Lemzy's currency converter")
    from_currency = input("Enter the currency you are converting from e.g NGN, USD, GBP: ").upper()
    to_currency = input("Enter the currency you are converting to e.g AUD, USD, GBP: ").upper()
    try:
        ammount = float(input("Enter the ammount: "))
    except ValueError:
        print("Invalid ammount, enter a digit")
        return
    # print("No Error: Welcome")
    result = convert(from_currency, to_currency, ammount)
    if result != None :
        print(f"{ammount}{from_currency} = {result:.2f}{to_currency}")
        print("Lemzy's currency converter")
    else:
        print("Conversion Error")

run()