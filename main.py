from bs4 import BeautifulSoup
import requests
import pandas as pd
import time
import regex as re

product_price= []
brand= []
description = []

headers = {
    "User-Agent": "Mozilla/5.0"
   }

for page_num in range(1, 4):
    url = f"https://www.rokomari.com/search?term=table%20fan&search_type=ALL&page={page_num}"

  
    
       
    res = requests.get(url, headers=headers)

    if res.status_code != 200:
        print(f"Page {page_num} failed: {res.status_code}")
        continue
    
    soup= BeautifulSoup(res.text, "lxml")


    products = soup.find_all("p", class_="book-price")
    for p in products:
      strike = p.find("strike")
      if strike:
        strike.extract()

      price = p.get_text(strip=True)
      price = int(re.sub(r"[^\d]", "", price))

      product_price.append(price)
    
    titles = soup.find_all("h4", class_="book-title")
    for t in titles:
      title = t.get_text(strip=True)
      description.append(title)

    brands = soup.find_all("p", class_="book-author")    
    for b in brands:
      brand_name = b.get_text(strip=True)
      clean_brand = brand_name.replace("Brand: ", "") 
      brand.append(clean_brand)

    time.sleep(1.5)

df=pd.DataFrame({  
        
    "Brand": brand,   
    "Description": description,
    "Price": product_price
})

print (df)
df.to_csv("rokomari.csv", index=False) 

print(f"\nTotal {len(df)} products scraped.")