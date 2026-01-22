import requests

API_KEY = "0c378b081f62eac34ddcd263"

base_currency = input("From currency (e.g., USD): ").upper()
target_currency = input("To currency (e.g., INR): ").upper()
amount = float(input("Enter amount: "))

url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/{base_currency}"

try:
    response = requests.get(url, timeout=10)

    # Check HTTP status
    if response.status_code != 200:
        print("HTTP Error:", response.status_code)
        exit()

   
    data = response.json()

except requests.exceptions.RequestException as e:
    print("Network error:", e)
    exit()
except ValueError:
    print("Invalid response received from API.")
    print("Response content:", response.text)
    exit()


if data.get("result") != "success":
    print("API Error:", data.get("error-type", "Unknown error"))
    exit()

rates = data["conversion_rates"]

if target_currency in rates:
    converted_amount = amount * rates[target_currency]
    print(f"{amount} {base_currency} = {converted_amount:.2f} {target_currency}")
else:
    print("Invalid target currency code.")
