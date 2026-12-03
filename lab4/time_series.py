# ПРАКТИЧЕСКАЯ РАБОТА №4, ВАРИАНТ 6
import pandas as pd
import numpy as np
import glob

# --- ПОДГОТОВКА ДАННЫХ ---
print("="*50)
print("Подготовка данных")
print("="*50)

order_files = sorted(glob.glob("data/orders_2024_*.csv"))
df_orders = pd.concat(
    [pd.read_csv(f, parse_dates=["order_datetime"]) for f in order_files], 
    ignore_index=True
)

# Переводим время в московское
df_orders["order_datetime_utc"] = df_orders["order_datetime"].dt.tz_localize("UTC")
df_orders["order_datetime_msk"] = df_orders["order_datetime_utc"].dt.tz_convert("Europe/Moscow")

print("Данные загружены. Первые 5 строк (время в МСК):")
print(df_orders[["order_id", "order_datetime", "order_datetime_msk"]].head())

# Считаем выручку
df_orders["revenue"] = df_orders["price"] * df_orders["quantity"]


# --- ЗАДАНИЕ 1: Недельная выручка ---
print("\n" + "="*50)
print("ЗАДАНИЕ 1: Недельная выручка и количество заказов")
print("="*50)

# Делаем время индексом для удобной агрегации
orders_ts = df_orders.set_index("order_datetime_msk").sort_index()

# Агрегируем по неделям ('W' - week)
weekly_revenue = orders_ts.resample("W").agg(
    orders_count=("order_id", "nunique"), # Используем nunique для уникальных заказов
    revenue_sum=("revenue", "sum")
)

print("Агрегация по неделям:")
print(weekly_revenue)


# --- ЗАДАНИЕ 2: Накопительная выручка ---
print("\n" + "="*50)
print("ЗАДАНИЕ 2: Накопительная выручка по неделям")
print("="*50)

weekly_revenue["revenue_cumulative"] = weekly_revenue["revenue_sum"].expanding().sum()
print("Накопительная выручка (expanding):")
print(weekly_revenue[["revenue_sum", "revenue_cumulative"]])


# --- ЗАДАНИЕ 3: Анализ достижения половины выручки ---
print("\n" + "="*50)
print("ЗАДАНИЕ 3: Неделя, на которой выручка превысила 50%")
print("="*50)

total_revenue = weekly_revenue["revenue_sum"].sum()
half_revenue = total_revenue / 2

# Находим первую неделю, где накопительная сумма больше половины
week_half = weekly_revenue[weekly_revenue["revenue_cumulative"] > half_revenue].iloc[0]

print(f"Общая выручка за все время: {total_revenue:,.2f} руб.")
print(f"Половина выручки: {half_revenue:,.2f} руб.")
print(f"\nВыручка превысила половину на неделе, заканчивающейся: {week_half.name.date()}")
print(f"Накопительная сумма на этот момент: {week_half['revenue_cumulative']:,.2f} руб.")
