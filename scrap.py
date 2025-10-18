import requests
from bs4 import BeautifulSoup
import pandas as pd

# Target website (demo e-commerce)
url = "https://webscraper.io/test-sites/e-commerce/static/computers/laptops"

# Step 1: Get the HTML content
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

# Step 2: Find all product containers
products = soup.find_all('div', class_='thumbnail')

# Step 3: Extract product info
data = []
for product in products:
    name = product.find('a', class_='title').text.strip()
    price = product.find('h4', class_='price float-end card-title pull-right').text.strip()
    description = product.find('p', class_='description').text.strip()
    reviews = product.find('p', class_='review-count float-end').text.strip()
    
    data.append({
        'Name': name,
        'Price': price,
        'Description': description,
        'Reviews': reviews
    })

# Step 4: Convert to DataFrame
df = pd.DataFrame(data)

# Step 5: Save to CSV
df.to_csv('product_prices.csv', index=False)

# Step 6: Print preview
print(df.head())
