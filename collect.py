from bs4 import BeautifulSoup
import os
import pandas as pd

d = {'title': [1, 2], 'price': [3, 4]}

for file in os.listdir("data"):
    try:
        with open(f"data/{file}", encoding="utf-8") as f:
            html_doc = f.read()

        soup = BeautifulSoup(html_doc, 'html.parser')
        t = soup.find("h2")
        title = t.get_text()
        
        # l = t.find("a")
        # link = "https://www.amazon.in/" + l['href']

        p = soup.find("span", attrs={"class": 'a-price'})
        price = p.get_text()
        d['title'].append(title)
        d['price'].append(price)
    except Exception as e:
        print(e)

df = pd.DataFrame(data=d)
# df.to_csv("data.csv")
df.to_csv("data.csv")