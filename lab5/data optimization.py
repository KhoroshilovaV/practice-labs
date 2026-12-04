# ПРАКТИЧЕСКАЯ РАБОТА №5, ВАРИАНТ 6

import pandas as pd
import numpy as np
import glob
import json
import os

print("="*50)
print("ПОДГОТОВКА ДАННЫХ")
print("="*50)

# --- 1. Загружаем и оптимизируем заказы ---
order_files = sorted(glob.glob("data/orders_2024_*.csv"))
orders_dtypes = {
    "order_id": "int32", 
    "user_id": "int32", 
    "product_id": "int16",
    "price": "float32", 
    "quantity": "int16", 
    "status": "category",
}

df_orders_opt = pd.concat(
    [pd.read_csv(f, dtype=orders_dtypes, parse_dates=["order_datetime"]) for f in order_files],
    ignore_index=True,
)

# --- 2. Загружаем события (JSON) ---
# Примечание: Убедитесь, что файл events_records.json лежит в папке data/
df_events_raw = pd.read_json("data/events_records.json", orient="records")

print(f"Заказы загружены. Размер: {df_orders_opt.shape}")
print(f"События загружены. Размер: {df_events_raw.shape}")


# =========================================================
print("\n" + "="*50)
print("ЗАДАНИЕ 1: Поиск аномальных пользователей (95-й перцентиль)")
print("="*50)

# Считаем выручку по каждому заказу
df_orders_opt["revenue"] = df_orders_opt["price"] * df_orders_opt["quantity"]

# Группируем по пользователям и считаем сумму
user_revenue = df_orders_opt.groupby("user_id")["revenue"].sum()

# Находим 95-й перцентиль
threshold_95 = user_revenue.quantile(0.95)
print(f"Порог 95-го перцентиля по выручке: {threshold_95:,.2f}")

# Фильтруем "аномальных" пользователей
top_users = user_revenue[user_revenue > threshold_95].sort_values(ascending=False)
print(f"Найдено аномальных пользователей: {len(top_users)}")
print("Топ-5 пользователей по выручке:")
print(top_users.head())


# =========================================================
print("\n" + "="*50)
print("ЗАДАНИЕ 2: Проверка топ-пользователей на дубликаты и странные статусы")
print("="*50)

# Получаем список ID этих пользователей
top_user_ids = top_users.index

# Берем только заказы этих пользователей
df_top_orders = df_orders_opt[df_orders_opt["user_id"].isin(top_user_ids)].copy()

# Ищем полные дубликаты (по всем ключевым полям)
duplicates = df_top_orders.duplicated(subset=["order_id", "user_id", "product_id", "order_datetime"])
print(f"Количество полных дубликатов заказов у топ-юзеров: {duplicates.sum()}")

# Смотрим на их статусы
print("\nРаспределение статусов у топ-юзеров:")
print(df_top_orders["status"].value_counts(dropna=False))

# Проверяем наличие подозрительных (неявных) пропусков в статусе
bad_values = ["", "none", "unknown", "-"]
strange_status = df_top_orders["status"].astype(str).str.lower().isin(bad_values)
print(f"Количество заказов со странным статусом: {strange_status.sum()}")


# =========================================================
print("\n" + "="*50)
print("ЗАДАНИЕ 3: Формирование отчета и сохранение в CSV")
print("="*50)

# Формируем итоговый DataFrame для отчета
report_df = pd.DataFrame({
    "user_id": top_users.index,
    "total_revenue": top_users.values
})

# Добавляем информацию о том, есть ли у них странные статусы или дубликаты
report_df["has_strange_status"] = report_df["user_id"].isin(
    df_top_orders[strange_status]["user_id"].unique()
)
report_df["has_duplicates"] = report_df["user_id"].isin(
    df_top_orders[duplicates]["user_id"].unique()
)

print("Список пользователей для расследования (первые 10 строк):")
print(report_df.head(10).to_string(index=False))

# Сохраняем в CSV для отчета
report_df.to_csv("suspicious_users.csv", index=False)
print("\n✅ Список сохранен в файл suspicious_users.csv")
