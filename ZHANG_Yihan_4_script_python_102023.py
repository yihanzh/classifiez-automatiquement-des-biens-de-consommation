import requests
import pandas as pd

url = "https://edamam-food-and-grocery-database.p.rapidapi.com/api/food-database/v2/parser"

querystring = {"ingr":"champagne"}

headers = {
	"X-RapidAPI-Key": "2060b19882msh9ff97522643d19cp182bc3jsn5107714fbcc3",
	"X-RapidAPI-Host": "edamam-food-and-grocery-database.p.rapidapi.com"
}

response = requests.get(url, headers=headers, params=querystring)
products_json = response.json()["hints"][:10]

list_products = []

# get foodId, label, category, foodContentsLabel, image of first 10 products
for element in products_json:
    list_products.append(element['food'])

df = pd.DataFrame(list_products)
df=df.replace(regex=';', value='.')
print(df)
df_final = df[['foodId', 'label', 'category', 'foodContentsLabel', 'image']]
df_final.to_csv('products.csv', sep=',')
