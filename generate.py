import numpy as np
import pandas as pd
import sqlite3

rng = np.random.default_rng(13)
n = 5000

products = pd.DataFrame({
    "product_id": [1, 2, 3, 4, 5],
    "product": ["Сахар", "Масло", "Свинина", "Пшеница", "Майонез"],
    "price": [60000, 110000, 220000, 16000, 150000],
    "cost_rub": [45000, 90000, 170000, 12000, 115000],
})

dates = pd.date_range("2025-01-01", "2026-11-30")
sales = pd.DataFrame({
    "order_id": range(1, n + 1),
    "date": rng.choice(dates, n),
    "product_id": rng.integers(1, 6, n),
    "region": rng.choice(["Москва", "Белгород", "Тамбов", "Самара"], n),
    "quantity_t": rng.uniform(1, 30, n).round(1),
})
base = sales["product_id"].map(products.set_index("product_id")["price"])
sales["price_rub"] = (base * rng.uniform(0.9, 1.1, n)).round().astype(int)
sales["date"] = sales["date"].dt.strftime("%Y-%m-%d")

# намеренные ошибки: пустые регионы и дубли
sales.loc[rng.choice(n, 20, replace=False), "region"] = None
sales = pd.concat([sales, sales.sample(30, random_state=13)])

products = products.drop(columns="price")
sales.to_csv("sales.csv", index=False, encoding="utf-8-sig")
products.to_csv("products.csv", index=False, encoding="utf-8-sig")
with sqlite3.connect("sales.db") as con:
    sales.to_sql("sales", con, index=False, if_exists="replace")


import os
print("ГОТОВО. Файлы здесь:", os.getcwd())