# === Практическая работа №7, Вариант 6 ===
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import glob

# --- Подготовка ---
orders_files = sorted(glob.glob("data/orders_2024_*.csv"))
df_orders = pd.concat([pd.read_csv(f) for f in orders_files], ignore_index=True)
df_orders["order_datetime"] = pd.to_datetime(df_orders["order_datetime"])
df_orders["revenue"] = df_orders["price"] * df_orders["quantity"]
df_orders["weekday"] = df_orders["order_datetime"].dt.day_name()

# --- 1. Bar chart по status ---
df_orders["status"].value_counts().plot(kind="bar", color="steelblue")
plt.title("Количество заказов по статусам")
plt.xlabel("Статус")
plt.ylabel("Количество заказов")
plt.show()

# --- 2. Доля каждого статуса ---
status_share = df_orders["status"].value_counts(normalize=True) * 100
print("Доля статусов (%):")
print(status_share.round(2))
status_share.plot(kind="pie", autopct="%1.1f%%")
plt.title("Доли статусов заказов")
plt.ylabel("")
plt.show()

# --- 3. Построить Pivot table weekday × status ---
pivot = pd.pivot_table(
    df_orders, index="weekday", columns="status",
    values="order_id", aggfunc="count", fill_value=0
)
print("Pivot table:")
print(pivot)

# --- 4. Heatmap ---
plt.figure(figsize=(10, 6))
sns.heatmap(pivot, annot=True, fmt="d", cmap="YlOrRd")
plt.title("Количество заказов по дням недели и статусам")
plt.show()

# --- 5. Проблемные заказы ---
pivot["problem"] = pivot.get("cancelled", 0) + pivot.get("refunded", 0)
print("Проблемные заказы по дням:")
print(pivot[["cancelled", "refunded", "problem"]])
print("День с максимумом проблемных заказов:", pivot["problem"].idxmax())
