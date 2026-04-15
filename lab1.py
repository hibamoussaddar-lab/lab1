import requests
from bs4 import BeautifulSoup

url = "https://github.com/search?q=mental+health+ai&type=repositories"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

# Find all links
links = soup.find_all("a")

for link in links:
    href = link.get("href", "")
    
    # Select only repo links
    if href.startswith("/") and href.count("/") == 2:
        repo_name = href.strip("/")
        print(repo_name)