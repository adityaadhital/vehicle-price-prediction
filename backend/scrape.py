import requests

api_url = "https://api.hamrobazaar.com/api/AppData?Id=F93D355F-CC20-4FFE-9CB7-6C7CDFF1D"
headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 12_0) AppleWebKit/537.36 (KHTML, like Gecko)",
    "Accept": "application/json, text/javascript, */*; q=0.01",
    "Referer": "https://hamrobazaar.com/",
}

print(f"Requesting API: {api_url}")
response = requests.get(api_url, headers=headers)
print(f"Status code: {response.status_code}")

print("Response content:")
print(response.text)  # Print raw response content

try:
    data = response.json()
    print("JSON parsed successfully.")
except Exception as e:
    print(f"Error parsing JSON: {e}")