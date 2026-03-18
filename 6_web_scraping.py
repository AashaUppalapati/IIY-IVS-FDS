import requests
from bs4 import BeautifulSoup

url = "https://example.com"
res = requests.get(url)
soup = BeautifulSoup(res.text, "html.parser")

tables = soup.find_all("table")
print("Tables found:", len(tables))
