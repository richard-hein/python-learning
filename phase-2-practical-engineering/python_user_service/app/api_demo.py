import requests

try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/1",
        timeout=10
    )
    
    response.raise_for_status()
    
    data = response.json()
    
    print("Name", data["name"])
    print("Email", data["email"])
    print("City", data["address"]["city"])
    

except requests.exceptions.Timeout:
    print("The API took too long to respond.")

except requests.exceptions.HTTPError as e:
    print(f"API returned an HTTP error: {e}")

except requests.exceptions.RequestException as e:
    print(f"Network or request failure: {e}")
    


    
