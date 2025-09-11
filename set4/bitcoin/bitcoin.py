import sys
import requests

def main():
    
    if len(sys.argv) != 2:
        sys.exit("Missing command-line argument")


    try:
        n = float(sys.argv[1])
    except ValueError:
        sys.exit("Command-line argument is not a number")


    try:

        api_key = "YourApiKey"
        url = f"https://rest.coincap.io/v3/assets/bitcoin?apiKey={api_key}"
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        price = float(data["data"]["priceUsd"])
    except requests.RequestException:
        sys.exit("Error fetching Bitcoin price")
    except (KeyError, ValueError, TypeError):
        sys.exit("Error parsing API response")

    total = n * price

    print(f"${total:,.4f}")


if __name__ == "__main__":
    main()

