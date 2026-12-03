# Практическая работа №3, Вариант 6
import pandas as pd
import numpy as np
import glob
import json
import os

# --- ЗАДАНИЕ 1: glob + concat ---
print("\n" + "="*20 + " ЗАДАНИЕ 1 " + "="*20)
print("Чтение всех CSV-файлов с помощью glob и pd.concat")

order_files = sorted(glob.glob("data/orders_2024_*.csv"))
print(f"Найдено файлов: {len(order_files)}")
print(f"Список файлов: {order_files}")

df_orders = pd.concat([pd.read_csv(f) for f in order_files], ignore_index=True)
print(f"\nРазмер объединённой таблицы (строки, столбцы): {df_orders.shape}")
print("\nПервые 5 строк:")
print(df_orders.head())


# --- ЗАДАНИЕ 2: Оптимальные dtype + parse_dates ---
print("\n" + "="*20 + " ЗАДАНИЕ 2 " + "="*20)
print("Оптимизация типов данных (dtype) и парсинг дат")

orders_dtypes = {
    "order_id": "int32", "user_id": "int32", "product_id": "int16",
    "price": "float32", "quantity": "int16", "status": "category",
}
df_orders_opt = pd.concat(
    [pd.read_csv(f, dtype=orders_dtypes, parse_dates=["order_datetime"]) for f in order_files],
    ignore_index=True,
)

print("Новые типы данных (dtypes):")
print(df_orders_opt.dtypes)

mem_raw = df_orders.memory_usage(deep=True).sum() / 1024**2
mem_opt = df_orders_opt.memory_usage(deep=True).sum() / 1024**2
print(f"\nПамять до оптимизации: {mem_raw:.2f} MB")
print(f"Память после оптимизации: {mem_opt:.2f} MB")
print(f"Экономия памяти: {100*(1-mem_opt/mem_raw):.1f}%")


# --- ЗАДАНИЕ 3: Уникальные пользователи и товары ---
print("\n" + "="*20 + " ЗАДАНИЕ 3 " + "="*20)
print("Подсчет уникальных пользователей, товаров, заказов и выручки")

unique_users = df_orders_opt["user_id"].nunique()
unique_products = df_orders_opt["product_id"].nunique()
df_orders_opt["revenue"] = df_orders_opt["price"] * df_orders_opt["quantity"]
total_orders = df_orders_opt["order_id"].nunique()
total_revenue = df_orders_opt["revenue"].sum()

print(f"Уникальных пользователей: {unique_users}")
print(f"Уникальных товаров: {unique_products}")
print(f"Всего заказов: {total_orders}")
print(f"Общая выручка: {total_revenue:,.2f}")


# --- ЗАДАНИЕ 4: summary.json ---
print("\n" + "="*20 + " ЗАДАНИЕ 4 " + "="*20)
print("Сохранение агрегированной статистики в summary.json")

summary = {
    "unique_users": int(unique_users),
    "unique_products": int(unique_products),
    "total_orders": int(total_orders),
    "total_revenue": float(round(total_revenue, 2)),
}
with open("summary.json", "w", encoding="utf-8") as f:
    json.dump(summary, f, ensure_ascii=False, indent=4)
print("Файл summary.json успешно создан. Содержимое:")
print(json.dumps(summary, ensure_ascii=False, indent=4))


# --- ЗАДАНИЕ 5: Экономия памяти за счёт category ---
print("\n" + "="*20 + " ЗАДАНИЕ 5 " + "="*20)
print("Оценка экономии памяти за счет типа category")

df_mem_after = df_orders.copy()
df_mem_after["status"] = df_mem_after["status"].astype("category")
mem_after = df_mem_after.memory_usage(deep=True).sum() / 1024**2

print(f"Память сырой таблицы: {mem_raw:.2f} MB")
print(f"Память после перевода status в category: {mem_after:.2f} MB")
print(f"Экономия только за счет category: {100*(1-mem_after/mem_raw):.1f}%\n")

comparison = pd.DataFrame({
    "Вариант": ["Сырой", "Сырой + status:category", "Полная оптимизация"],
    "Память (MB)": [round(mem_raw, 2), round(mem_after, 2), round(mem_opt, 2)],
})
print("Итоговое сравнение потребления памяти:")
print(comparison)
