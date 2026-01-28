import csv
import json

USD_TO_INR = 83

clean_data = []
seen = set()

with open("sales.csv", "r") as file:
    reader = csv.reader(file)

    for row in reader:
        product_id = int(row[0].strip())
        product = row[1].replace('"', '').strip()

        price_str = row[2].replace('$', '').strip()
        price_usd = float(price_str)
        price_inr = round(price_usd * USD_TO_INR, 2)

        country = row[3].strip()

        key = (product, price_usd)
        if key in seen:
            continue
        seen.add(key)

        clean_data.append({
            "product_id": product_id,
            "product": product,
            "price_inr": price_inr,
            "country": country
        })

with open("clean_sales.json", "w") as json_file:
    json.dump(clean_data, json_file, indent=4)

print("Clean sales data saved to clean_sales.json")
 