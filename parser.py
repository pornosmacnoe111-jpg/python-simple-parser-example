import requests
from bs4 import BeautifulSoup
import csv
import time
URL_a = "https://quotes.toscrape.com/page/{}/"
H = {
    "User-Agent": "Mozilla/5.0"
}
D = []
for P in range(1, 6):
    URL_b = URL_a.format(P)
    print(f"Page: {P}")
    R = requests.get(URL_b, headers=H)
    if R.status_code != 200:
        print("Error:", R.status_code)
        break
    S = BeautifulSoup(R.text, "html.parser")
    Q = S.find_all("div", class_="quote")
    for i in Q:
        T = i.find("span", class_="text").text
        A = i.find("small", class_="author").text
        D.append([T, A])
    time.sleep(1)
with open("data.csv", "w", newline="", encoding="utf-8") as f:
    W = csv.writer(f)
    W.writerow(["Text", "Author"])
    W.writerows(D)
print("Done")