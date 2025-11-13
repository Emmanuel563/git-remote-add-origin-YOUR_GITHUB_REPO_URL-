import requests
import json

# Define the new API URL for Dogecoin price
API_URL = "https://api.coingecko.com/api/v3/simple/price?ids=dogecoin&vs_currencies=usd"

print("--- Fetching Live DOGE Price ---")

try:
    response = requests.get(API_URL)
    response.raise_for_status() 

    # The data structure is different: it's data['dogecoin']['usd']
    data = response.json()
    
    # Extract the price
    price = data['dogecoin']['usd']
    
    # Print the result formatted nicely
    print(f"Dogecoin Price (USD): ${price}")
    print(f"API Source: CoinGecko")

except requests.exceptions.RequestException as e:
    print(f"ERROR: Could not fetch data. Check your connection. ({e})")
except KeyError:
    # Handles error if the API data structure changes
    print("ERROR: Failed to parse price data from the API.")

print("Script finished.")

