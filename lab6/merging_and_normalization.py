# ПРАКТИЧЕСКАЯ РАБОТА №6, ВАРИАНТ 6

import pandas as pd
import numpy as np
import glob

print("="*50)
print("ШАГ 1: ЗАГРУЗКА ДАННЫХ")
print("="*50)

# Загрузка заказов из CSV
order_files = sorted(glob.glob("data/orders_2024_*.csv"))
df_orders = pd.concat(
    [pd.read_csv(f, parse_dates=["order_datetime"]) for f in order_files], 
    ignore_index=True
)

# Загрузка товаров из Excel
df_products = pd.read_excel("data/products.xlsx")

print("-ШАГ 1: ДАННЫЕ ЗАГРУЖЕНЫ")
print(f"Заказы: {df_orders.shape}, Товары: {df_products.shape}")


print("\n" + "="*50)
print("ШАГ 2: ОБЪЕДИНЕНИЕ ТАБЛИЦ")
print("="*50)

# Объединяем заказы с товарами по ключу product_id
df_orders_prod = df_orders.merge(df_products, on="product_id", how="left")

print("-ШАГ 2: ТАБЛИЦЫ ОБЪЕДИНЕНЫ")
# Выводим первые 5 строк с нужными колонками (как на скриншоте)
print(df_orders_prod[["order_id", "product_id", "product_name", "category_name"]].head())


print("\n" + "="*50)
print("ШАГ 3: ЗАДАНИЕ 1 (СРЕДНИЙ И МЕДИАННЫЙ ЧЕК)")
print("="*50)

# Вычисляем выручку
df_orders_prod["revenue"] = df_orders_prod["price"] * df_orders_prod["quantity"]

# Группируем по user_id и считаем средний и медианный чек
user_checks = df_orders_prod.groupby("user_id")["revenue"].agg(
    avg_check="mean",
    median_check="median"
)

print("-ЗАДАНИЕ 1: СРЕДНИЙ И МЕДИАННЫЙ ЧЕК")
print(user_checks.head())


print("\n" + "="*50)
print("ШАГ 4: ЗАДАНИЕ 2 (Z-НОРМАЛИЗАЦИЯ)")
print("="*50)

# Z-нормализация среднего чека
user_checks["avg_check_z"] = (user_checks["avg_check"] - user_checks["avg_check"].mean()) / user_checks["avg_check"].std()

# Z-нормализация медианного чека
user_checks["median_check_z"] = (user_checks["median_check"] - user_checks["median_check"].mean()) / user_checks["median_check"].std()

print("-ЗАДАНИЕ 2: ПОСЛЕ Z-НОРМАЛИЗАЦИИ")
print(user_checks[["avg_check", "avg_check_z", "median_check", "median_check_z"]].head())


print("\n" + "="*50)
print("ШАГ 5: ЗАДАНИЕ 3 (ПОИСК ЭКСТРЕМУМОВ)")
print("="*50)

# Находим пользователей с максимальным и минимальным Z-значением среднего чека
max_z_user = user_checks.loc[user_checks["avg_check_z"].idxmax()]
min_z_user = user_checks.loc[user_checks["avg_check_z"].idxmin()]

print("-ЗАДАНИЕ 3: РЕЗУЛЬТАТЫ")
print("Пользователь с самым ВЫСОКИМ нормализованным средним чеком:")
print(f"ID: {max_z_user.name} | Чек: {max_z_user['avg_check']:.2f} | Z-оценка: {max_z_user['avg_check_z']:.2f}\n")

print("Пользователь с самым НИЗКИМ нормализованным средним чеком:")
print(f"ID: {min_z_user.name} | Чек: {min_z_user['avg_check']:.2f} | Z-оценка: {min_z_user['avg_check_z']:.2f}")
