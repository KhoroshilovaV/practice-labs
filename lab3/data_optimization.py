# Практическая работа №3, Вариант 6
import pandas as pd
import numpy as np
import glob
import json
import os

# --- 1. glob + concat ---
order_files = sorted(glob.glob("data/orders_2024_*.csv"))
print("Файлы:", order_files)
df_orders = pd.concat([pd.read_csv(f) for f in order_files], ignore_index=True)
print("Размер:", df_orders.shape)
print(df_orders.head())

# --- 2. Оптимальные dtype + parse_dates ---
orders_dtypes = {
    "order_id": "int32", "user_id": "int32", "product_id": "int16",
    "price": "float32", "quantity": "int16", "status": "category",
}
df_orders_opt = pd.concat(
    [pd.read_csv(f, dtype=orders_dtypes, parse_dates=["order_datetime"]) for f in order_files],
    ignore_index=True,
)
print(df_orders_opt.dtypes)
print(df_orders_opt.info(memory_usage="deep"))

mem_raw = df_orders.memory_usage(deep=True).sum() / 1024**2
mem_opt = df_orders_opt.memory_usage(deep=True).sum() / 1024**2
print(f"Память до: {mem_raw:.2f} MB, после: {mem_opt:.2f} MB, экономия: {100*(1-mem_opt/mem_raw):.1f}%")

# --- 3. Уникальные пользователи и товары ---
unique_users = df_orders_opt["user_id"].nunique()
unique_products = df_orders_opt["product_id"].nunique()
df_orders_opt["revenue"] = df_orders_opt["price"] * df_orders_opt["quantity"]
total_orders = df_orders_opt["order_id"].nunique()
total_revenue = df_orders_opt["revenue"].sum()
print("Уникальных пользователей:", unique_users)
print("Уникальных товаров:", unique_products)
print("Всего заказов:", total_orders)
print(f"Общая выручка: {total_revenue:,.2f}")

# --- 4. summary.json ---
summary = {
    "unique_users": int(unique_users),
    "unique_products": int(unique_products),
    "total_orders": int(total_orders),
    "total_revenue": float(round(total_revenue, 2)),
}
with open("summary.json", "w", encoding="utf-8") as f:
    json.dump(summary, f, ensure_ascii=False, indent=4)
print(json.dumps(summary, ensure_ascii=False, indent=4))

# --- 5. Экономия памяти за счёт category ---
df_mem_after = df_orders.copy()
df_mem_after["status"] = df_mem_after["status"].astype("category")
mem_after = df_mem_after.memory_usage(deep=True).sum() / 1024**2
print(f"Экономия только за счёт category: {100*(1-mem_after/mem_raw):.1f}%")

comparison = pd.DataFrame({
    "Вариант": ["Сырой", "Сырой + status:category", "Полная оптимизация"],
    "Память (MB)": [round(mem_raw, 2), round(mem_after, 2), round(mem_opt, 2)],
})
print(comparison)
