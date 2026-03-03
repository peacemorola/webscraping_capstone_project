
import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

headers = {
    "User-Agent": "Mozilla/5.0"
}

category_urls = [
    "https://ukbusinessportal.co.uk/category/restaurants",
    "https://ukbusinessportal.co.uk/category/construction",
    "https://ukbusinessportal.co.uk/category/real-estate"
]

all_data = []

for category_url in category_urls:
    print(f"Scraping category: {category_url}")
    
    for page in range(1, 4):  # Adjust page range if needed
        url = f"{category_url}?page={page}"
        response = requests.get(url, headers=headers)
        
        if response.status_code != 200:
            print(f"Failed to retrieve {url}")
            continue
        
        soup = BeautifulSoup(response.text, "lxml")
        
        businesses = soup.find_all("div", class_="listing-item")  # Inspect to confirm class
        
        for business in businesses:
            name = business.find("h2").text.strip() if business.find("h2") else "N/A"
            address = business.find("span", class_="address").text.strip() if business.find("span", class_="address") else "N/A"
            phone = business.find("span", class_="phone").text.strip() if business.find("span", class_="phone") else "N/A"
            
            all_data.append({
                "Business Name": name,
                "Address": address,
                "Phone": phone,
                "Category URL": category_url
            })
        
        time.sleep(2)  # Be polite to the server

df = pd.DataFrame(all_data)
df.to_csv("business_data.csv", index=False)

print("Scraping completed successfully!")
